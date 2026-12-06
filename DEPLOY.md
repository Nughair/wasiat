# Deployment

Target: onyx-1 testnet. Realm: https://onyx.testnets.gno.land/r/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/wasiat (pending faucet funding of the deployer).

```bash
gnokey maketx addpkg -pkgpath gno.land/p/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/faraid -pkgdir p/faraid \
  -gas-fee 1000000ugnot -gas-wanted 50000000 -broadcast -chainid <chain-id> -remote <rpc> dex
gnokey maketx addpkg -pkgpath gno.land/r/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/wasiat -pkgdir r/wasiat \
  -gas-fee 1000000ugnot -gas-wanted 50000000 -broadcast -chainid <chain-id> -remote <rpc> dex
```
