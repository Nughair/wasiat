# Deployment

Live on Onyx (`onyx-1`, RPC https://rpc.onyx.testnets.gno.land:443):

- https://onyx.testnets.gno.land/r/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/wasiat
- Package tx `beVqy6kanOcD2HQIUxHR9b2sUpojMMQSrqudit/JbHI=`, realm tx `xQJ0YRCtNYNZXDr2Wy6ZZ4RHPPfIkVBzu4OTXIcxsGg=`

Redeploy under your own address (replace `g1...` and `KEY`):

```bash
gnokey maketx addpkg -pkgpath gno.land/p/g1.../faraid -pkgdir p/faraid -gas-fee 5000000ugnot -gas-wanted 80000000 \
  -max-deposit 100000000ugnot -broadcast -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 KEY
gnokey maketx addpkg -pkgpath gno.land/r/g1.../wasiat -pkgdir r/wasiat -gas-fee 5000000ugnot -gas-wanted 80000000 \
  -max-deposit 100000000ugnot -broadcast -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 KEY
```
(imports and `home()` in render.gno use the original namespace; rewrite them first.)
