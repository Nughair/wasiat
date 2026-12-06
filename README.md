# Wasiat: an estate that executes itself

Wasiat is a realm on gno.land for one of the oldest problems in finance: **what happens to your coins when you die.**

You lock GNOT in an estate, name your heirs by their relation to you, optionally leave bequests to people who are not heirs, and check in now and then. While you check in, the money is yours and you can withdraw it any time. If you go silent past your check-in period, anyone can start a claim. If you still don't check in during the grace period, the realm divides the estate by **fara'id** (the Islamic inheritance rules followed by about 1.9 billion people) and pays every heir in one transaction.

No lawyer, no custodian, no seed phrase taped under a drawer, and no family arguing over the arithmetic: every share comes with the verse or rule behind it.

- **Realm:** `gno.land/r/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/wasiat`
- **Package:** `gno.land/p/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/faraid` (importable fara'id engine with exact rational arithmetic)
- **Live on Onyx testnet (`onyx-1`):** https://onyx.testnets.gno.land/r/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/wasiat
- **Calculator, no wallet:** https://onyx.testnets.gno.land/r/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/wasiat:calc?wife=1&sons=2&daughters=1&father=1&mother=1&gnot=1200
- **Demo estate (live, 5 GNOT):** https://onyx.testnets.gno.land/r/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/wasiat:e/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43
- **Source on gnoweb:** https://onyx.testnets.gno.land/r/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/wasiat$source

Demo video: [wasiat_demo.mp4](https://github.com/Nughair/wasiat/releases/download/v0.1.0/wasiat_demo.mp4)

| Calculator | Executed estate |
|---|---|
| ![calculator](media/02_calc.png) | ![executed](media/07_grandpa_executed.png) |

## Try it without a wallet

The realm doubles as a fara'id calculator that renders in gnoweb. Click `+`/`−` next to each relative and the table updates:

```
/r/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/wasiat:calc?wife=1&sons=2&daughters=1&father=1&mother=1&gnot=1200
```

| Heir | Share of the estate | Each | Why |
|---|---|---|---|
| wife | 1/8 = 150 GNOT | 1/8 = 150 GNOT | 1/8 shared by the wives: the deceased left children (An-Nisa 4:12) |
| mother | 1/6 = 200 GNOT | 1/6 = 200 GNOT | 1/6: the deceased left children (An-Nisa 4:11) |
| father | 1/6 = 200 GNOT | 1/6 = 200 GNOT | 1/6: the deceased left a son (An-Nisa 4:11) |
| 2 × son | 13/30 = 520 GNOT | 13/60 = 260 GNOT | residuary: sons take what is left, a son taking twice a daughter's share |
| daughter | 13/120 = 130 GNOT | 13/120 = 130 GNOT | residuary with their brothers, half a son's share each (An-Nisa 4:11) |

## How an estate works

| Step | Call | Who |
|---|---|---|
| Open an estate, sending GNOT | `Open(checkInDays, message)` (or `OpenMinutes` for demos) | owner |
| Name heirs | `AddHeir(addr, relation, name)`, `RemoveHeir(addr)` | owner |
| Leave bequests (≤ 1/3 total, never to an heir) | `SetBequest(addr, basisPoints, note)` | owner |
| Prove you're alive (cancels any claim) | `CheckIn()` | owner |
| Add or take money | `Deposit()`, `Withdraw(amount)`, `Close()` | owner |
| Owner silent past the check-in period | `Claim(owner)` | anyone |
| Grace period over, owner still silent | `Execute(owner)` | anyone |

The grace period is a quarter of the check-in period, clamped between 10 minutes and 30 days, so a 1-year check-in gives the owner 3 more months to answer a claim. Each estate page (`:e/<owner address>`) shows its status, countdown, the plan "if divided today", and one-click transaction links for every action.

## What the fara'id engine covers

- **Heirs:** husband, up to four wives, sons, daughters, father, mother, full brothers, full sisters.
- **Fixed shares** (furud) from An-Nisa 4:11, 4:12 and 4:176.
- **Residuaries** ('asabah): sons, father, brothers, and daughters/sisters "with" a brother (bil-ghair) or sisters with daughters (ma'al-ghair). A male takes twice a female's share.
- **Exclusion** (hajb): siblings are blocked by a son or the father.
- **The two 'Umariyyah cases:** the mother takes a third of what remains after the spouse.
- **'Awl:** when fixed shares add up to more than the estate, all are reduced in proportion (e.g. a husband and two sisters: 3/7 and 4/7).
- **Radd:** a surplus returns to the blood heirs in proportion; to the spouse only when nobody else inherits.
- **Wasiyyah:** bequests are capped at one third, and an heir can't receive one (la wasiyyata li warith).

All arithmetic is exact fractions (`faraid.Frac`); shares always add up to exactly 1, and payouts round down with the dust going to the first heir.

**Not covered:** grandparents, grandchildren, half-siblings, more distant relatives, and debts. When these apply, ask a scholar. This is a tool, not a fatwa.

### Use the engine from your own realm

```go
import "gno.land/p/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/faraid"

res := faraid.Compute(faraid.Family{Husband: true, Daughters: 2, Father: true, Mother: true})
for _, s := range res.Shares {
	println(s.Relation, s.Total.String(), s.Basis) // husband 1/5 ..., daughter 8/15 ...
}
println(res.Awl) // true: 1/4 + 2/3 + 1/6 + 1/6 = 15/12
```

## Safety

- Only the owner can withdraw, change heirs or bequests, or close. Every owner action also counts as a check-in.
- A claim needs the check-in period to have passed, and the owner can cancel it during the grace period.
- `Open` and `Deposit` only accept direct user calls with `ugnot`, so another realm can't fake a deposit.
- An executed or closed estate is frozen; you can open a new one after closing.

## Run it locally

```bash
# tests (package + realm)
cd p/faraid && gno test -v .
cd ../../r/wasiat && gno test -v .

# local chain + gnoweb at http://127.0.0.1:8888/r/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/wasiat
gnodev local
```

`demo.sh` has a `call` helper used to script the demo estates in the video.

## Deployment

Deployed to Onyx (`onyx-1`) on 6 Dec 2026 under the deployer's own namespace:

- Package `gno.land/p/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/faraid` (tx `beVqy6kanOcD2HQIUxHR9b2sUpojMMQSrqudit/JbHI=`)
- Realm `gno.land/r/g1pt8lc7x3uqex5rftxwczr9a59x7xtmezpjrc43/wasiat` (tx `xQJ0YRCtNYNZXDr2Wy6ZZ4RHPPfIkVBzu4OTXIcxsGg=`)

Redeploy with [DEPLOY.md](DEPLOY.md).

## License

MIT
