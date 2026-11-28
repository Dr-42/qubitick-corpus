#!/bin/sh
# Run tectonic out of a nix store, under proot.
#
# There is no system TeX here and no /nix: the store binaries were built against
# /nix/store/..., which only exists inside nix-portable's proot root. This wrapper
# supplies that root, and points tectonic's bundle cache inside the store so its
# downloads survive between runs.
#
# The store lives outside the repo (it is 800 MB of glibc, fonts and tectonic):
#   QUBITICK_NIXSTORE  the store root            (default /home/dsh/genspace/.nixstore)
#   QUBITICK_TECTONIC  the tectonic binary       (default the wrapped 0.17.0 below)
set -e

WS=${QUBITICK_NIXSTORE:-/home/dsh/genspace/.nixstore}
NP=$WS/.nix-portable
TECTONIC=${QUBITICK_TECTONIC:-$NP/nix/store/7zcyxxzzx9ql313dp5qfb8xrkc43qbl1-tectonic-wrapped-0.17.0/bin/tectonic}

for p in "$NP/bin/proot" "$NP/emptyroot" "$TECTONIC"; do
    if [ ! -e "$p" ]; then
        echo "tectonic.sh: missing $p" >&2
        echo "tectonic.sh: see README, 'Building the PDF'" >&2
        exit 1
    fi
done

export TECTONIC_CACHE_DIR=${TECTONIC_CACHE_DIR:-$WS/cache}

exec "$NP/bin/proot" -r "$NP/emptyroot" \
    -b "$NP/nix:/nix" \
    -b /dev:/dev -b /proc:/proc -b /sys:/sys -b /tmp:/tmp \
    -b /usr:/usr -b /lib:/lib -b /lib64:/lib64 -b /bin:/bin -b /etc:/etc \
    -b /home:/home \
    "$TECTONIC" "$@"