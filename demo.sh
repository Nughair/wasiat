#!/bin/bash
# Local demo against gnodev (chain-id dev). Usage: call <home> <key> <pw> <func> [send] -- args...
R=gno.land/r/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/wasiat
REMOTE=${REMOTE:-127.0.0.1:26657}
CHAIN=${CHAIN:-dev}
call() {
  local home=$1 key=$2 pw=$3 fn=$4 send=$5; shift 5
  local a=(); for x in "$@"; do a+=(-args "$x"); done
  local s=(); [ -n "$send" ] && s=(-send "$send")
  printf '%s\n' "$pw" | ~/go/bin/gnokey maketx call -pkgpath $R -func $fn "${a[@]}" "${s[@]}" \
    -gas-fee 1000000ugnot -gas-wanted 30000000 -broadcast -chainid $CHAIN -remote $REMOTE \
    -home $home -insecure-password-stdin $key 2>&1 | grep -E "OK|ERROR|panic|GAS USED|error" | head -3
}
