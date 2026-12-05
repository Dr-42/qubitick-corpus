"""The MCP server answers over stdio, and its tools read the DAG the corpus holds.

One server process is started for the whole class -- loading the corpus is the 5s
`store.ingest`, so it is done once -- and every assertion goes through the protocol:
`initialize`, `tools/list`, `tools/call`. That way the test covers the transport and
the answers together, which is what a client sees.
"""
import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SERVER = os.path.join(ROOT, "tools", "mcp_dag.py")

TOOLS = {"qbit_block", "qbit_uses", "qbit_usedby", "qbit_closure", "qbit_path",
         "qbit_impact", "qbit_search", "qbit_checks", "qbit_ledger", "qbit_validate"}


class TestMcpServer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.proc = subprocess.Popen(
            [sys.executable, SERVER], cwd=ROOT, text=True,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        cls.next_id = 0

    @classmethod
    def tearDownClass(cls):
        for pipe in (cls.proc.stdin, cls.proc.stdout, cls.proc.stderr):
            pipe.close()
        cls.proc.wait(timeout=30)

    def rpc(self, method, params=None, notify=False):
        """One request, one response. Returns the parsed message."""
        mid = None if notify else f"t{self.next_id}"
        if mid:
            self.next_id += 1
        msg = {"jsonrpc": "2.0", "method": method}
        if mid:
            msg["id"] = mid
        if params is not None:
            msg["params"] = params
        self.proc.stdin.write(json.dumps(msg) + "\n")
        self.proc.stdin.flush()
        if notify:
            return None
        line = self.proc.stdout.readline()
        self.assertTrue(line, "the server closed its output")
        return json.loads(line)

    def call(self, name, args=None, expect_error=False):
        """A tools/call, returning its text."""
        got = self.rpc("tools/call", {"name": name, "arguments": args or {}})
        self.assertIn("result", got, got)
        result = got["result"]
        text = "".join(part["text"] for part in result["content"])
        self.assertEqual(bool(result.get("isError")), expect_error, text[:400])
        return text

    # ------------------------------------------------------------------ protocol
    def test_initialize_announces_the_server(self):
        got = self.rpc("initialize", {"protocolVersion": "2024-11-05",
                                      "clientInfo": {"name": "test"}})
        info = got["result"]
        self.assertEqual(info["serverInfo"]["name"], "qubitick-dag")
        self.assertEqual(info["protocolVersion"], "2024-11-05")
        self.assertIn("tools", info["capabilities"])
        self.rpc("notifications/initialized", notify=True)

    def test_tool_list_is_complete_and_well_formed(self):
        tools = self.rpc("tools/list")["result"]["tools"]
        self.assertEqual({t["name"] for t in tools}, TOOLS)
        for tool in tools:
            schema = tool["inputSchema"]
            self.assertEqual(schema["type"], "object")
            for req in schema["required"]:
                self.assertIn(req, schema["properties"], tool["name"])
            self.assertTrue(tool["description"])

    def test_unknown_method_is_refused(self):
        got = self.rpc("no/such/method")
        self.assertEqual(got["error"]["code"], -32601)

    def test_unknown_tool_and_missing_argument_are_errors(self):
        self.assertIn("unknown tool", self.call("qbit_nope", expect_error=True))
        self.assertIn("missing argument", self.call("qbit_uses", expect_error=True))
        self.assertIn("unknown block id",
                      self.call("qbit_block", {"id": "T.NO.9.9"}, expect_error=True))

    def test_ping_and_a_malformed_line_do_not_stop_the_server(self):
        self.assertEqual(self.rpc("ping")["result"], {})
        self.proc.stdin.write("not json\n")
        self.proc.stdin.flush()
        got = json.loads(self.proc.stdout.readline())
        self.assertEqual(got["error"]["code"], -32700)
        self.assertEqual(self.rpc("ping")["result"], {})   # still answering

    # --------------------------------------------------------------------- tools
    def test_block_prints_every_field(self):
        text = self.call("qbit_block", {"id": "M.BT.3.2"})
        self.assertIn("M.BT.3.2 [method, BT tier 3]", text)
        for label in ("STMT", "PROOF", "DOI"):
            self.assertIn(label, text)
        self.assertIn("Haar", text)                       # the prose and the reference

    def test_a_row_carries_its_own_citations(self):
        """The granularity the graph has: a citation belongs to a row, not a block."""
        text = self.call("qbit_uses", {"id": "T.BO.4.4", "row": 3})
        ids = [i for i in ("T.BO.0.8", "T.BO.4.3", "T.QB.0.15") if i in text]
        self.assertEqual(ids, ["T.BO.0.8", "T.BO.4.3", "T.QB.0.15"])
        self.assertIn("row 3", text)
        whole = self.call("qbit_uses", {"id": "T.BO.4.4"})
        rows = [l for l in whole.splitlines() if l.startswith("Proof row ")]
        self.assertEqual(len(rows), 5)                    # the proof has five rows
        biggest = max(rows, key=lambda r: r.count(","))
        self.assertTrue(biggest.startswith("Proof row 3"))

    def test_reading_order_confines_an_import(self):
        """An M block reads before its tier, so it cannot reach the tier's definitions."""
        text = self.call("qbit_closure", {"id": "M.BT.2.2"})
        self.assertIn("M.BT.2.2", text)
        self.assertIn("including itself", text)
        for line in text.splitlines():
            self.assertNotIn("D.BT.2.", line)

    def test_closure_direction_is_checked(self):
        self.assertIn("direction must be",
                      self.call("qbit_closure", {"id": "A.1", "direction": "sideways"},
                                expect_error=True))

    def test_impact_counts_the_reverse_closure(self):
        union = self.call("qbit_impact", {"id": "A.1"})
        self.assertIn("463 blocks rest on A.1", union)          # over both edge sets
        cited = self.call("qbit_impact", {"id": "A.1", "via": "citation"})
        self.assertIn("437 blocks rest on A.1", cited)          # citations alone
        self.assertIn("checks that would need re-running", union)

    def test_path_names_the_row_each_step_is_made_in(self):
        text = self.call("qbit_path", {"from": "T.BO.4.4", "to": "A.1", "via": "citation"})
        self.assertIn("Proof row", text)
        union = self.call("qbit_path", {"from": "T.BO.4.4", "to": "A.1"})
        self.assertIn("over both edges", union)
        self.assertIn("no citation chain",
                      self.call("qbit_path", {"from": "A.1", "to": "T.BO.4.4"}))

    def test_via_selects_an_edge_set(self):
        """The Basis fields let citation alone reach any theorem's axiom spine;
        a method block never cites outward, so it still has no citation chain."""
        self.assertIn("rests on A.2 through 3 steps over citation edges",
                      self.call("qbit_path", {"from": "T.IT.6.2", "to": "A.2",
                                              "via": "citation"}))
        self.assertIn("no citation chain",
                      self.call("qbit_path", {"from": "M.BT.3.1", "to": "A.2",
                                              "via": "citation"}))
        self.assertIn("rests on A.2", self.call("qbit_path", {"from": "T.IT.6.2",
                                                              "to": "A.2"}))
        syms = self.call("qbit_uses", {"id": "T.BT.1.1", "via": "symbol"})
        self.assertIn("names the symbol of", syms)
        self.assertNotIn("cites, one line per row", syms)
        cited = self.call("qbit_uses", {"id": "T.BT.1.1", "via": "citation"})
        self.assertNotIn("names the symbol of", cited)
        self.assertIn("via must be one of",
                      self.call("qbit_uses", {"id": "T.BT.1.1", "via": "telepathy"},
                                expect_error=True))

    def test_search_reads_prose_and_fields(self):
        text = self.call("qbit_search", {"q": "Haar"})
        self.assertIn("M.BT.3.2", text)
        self.assertIn("3 blocks match", text)

    def test_checks_report_the_binding(self):
        text = self.call("qbit_checks")
        self.assertIn("260 checks", text)
        self.assertIn("no check names T.BT.1.1",
                      self.call("qbit_checks", {"id": "T.BT.1.1"}))

    def test_ledger_applies_the_capacity_law(self):
        text = self.call("qbit_ledger", {})
        self.assertIn("capacity law", text)
        self.assertIn("log2 G", text)
        one = self.call("qbit_ledger", {"id": "M.BT.3.1"})
        self.assertIn("n=87", one)
        self.assertIn("cited by 87", one)

    def test_validate_is_clean(self):
        text = self.call("qbit_validate")
        self.assertIn("465", text)
        self.assertIn("3766", text)
        self.assertIn("1229", text)
        self.assertIn("dangling citations  0", text)
        self.assertIn("emit(db) == markdown  True", text)
        self.assertIn("4464 symbol pairs", text)
        self.assertIn("roots               A.1, A.2", text)
        self.assertIn("reaching an atom    465 of 465", text)
        self.assertIn("definitions with an edge  148 of 148", text)
        self.assertIn("verdict: clean", text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
