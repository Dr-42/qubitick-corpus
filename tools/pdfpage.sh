#!/bin/sh
# Render PDF pages to PNG, or search them for text, using the poppler in the
# same nix store tectonic comes from.
#
#   tools/pdfpage.sh page  N build/corpus.pdf out      -> out-NN.png, 118 dpi
#   tools/pdfpage.sh text  build/corpus.pdf out.txt    -> layout text, form feeds
#                                                        between pages
#
# There is no poppler on PATH and no /nix; the store binaries are built against
# /nix/store, which only exists inside nix-portable's proot root, so both the
# store and the root are mounted exactly as tools/tectonic.sh does.
set -e

WS=${QUBITICK_NIXSTORE:-/home/dsh/genspace/.nixstore}
NP=$WS/.nix-portable
STORE=$NP/nix/store
POPPLER=$(ls -d "$STORE"/*poppler-utils-*/bin 2>/dev/null | head -1)

if [ -z "$POPPLER" ]; then
    echo "pdfpage.sh: no poppler-utils in $STORE" >&2
    exit 1
fi

case "$1" in
    page)
        shift
        PAGE=$1; PDF=$2; OUT=$3; DPI=${4:-118}
        BIN=pdftoppm
        set -- -png -r "$DPI" -f "$PAGE" -l "$PAGE" "$PDF" "$OUT"
        ;;
    text)
        shift
        BIN=pdftotext
        set -- -layout "$1" "$2"
        ;;
    *)
        echo "usage: pdfpage.sh page N FILE.pdf OUT [dpi] | pdfpage.sh text FILE.pdf OUT.txt" >&2
        exit 2
        ;;
esac

exec "$NP/bin/proot" -r "$NP/emptyroot" \
    -b "$NP/nix:/nix" \
    -b /dev:/dev -b /proc:/proc -b /sys:/sys -b /tmp:/tmp \
    -b /usr:/usr -b /lib:/lib -b /lib64:/lib64 -b /bin:/bin -b /etc:/etc \
    -b /home:/home \
    "$POPPLER/$BIN" "$@"
