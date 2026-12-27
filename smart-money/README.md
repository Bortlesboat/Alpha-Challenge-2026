# Smart Money · What could you see on the announcement date?

**Spoilers for [Wintermute's Smart Money challenge](https://github.com/WintermuteResearch/Alpha-Challenge-2026/blob/c42931baa3bcc8ebdf14357ba125701f6ec2a25a/challenges/05-smart-money/README.md).**

The two payments from the address labeled Bridge arrived in July 2026. Aligned announced its Series A in April 2024. If you used the full transfer history to identify investors in that round, you would be using evidence from more than two years in the future.

I started with the four identifications published by [Ashiq](https://ashiq.co.za/posts/Wintermute-Alpha-Solves/) and [Yashish Khurana](https://github.com/yashishkhurana/wintermute-alpha-challenge-2026#05--smart-money-analysis-100). I wanted to check which conclusions still held if I stopped the clock on the day each round became public.

| Clue in the challenge | Identification | What the evidence supports |
| --- | --- | --- |
| [A · 0xAf09…Dc95](https://eth.blockscout.com/address/0xAf0970A06BD17AD57f63d633be7f7039EB69Dc95) | C3 Protocol | Timing fits the round. The address attribution comes from the write-ups. |
| [0xC29A…8C1f](https://eth.blockscout.com/address/0xC29Af06142138F893e3f1C1D11Aa98C3313B8C1f) | Node Capital | Node publicly confirmed its participation. The transfer alone cannot identify the sender. |
| [B · 0xe53e…AC8f](https://eth.blockscout.com/address/0xe53ec250fDF41e52d22fEF1f76DeE92A9377AC8f) | Aligned Layer | The public financing and the address activity overlap. The round size alone cannot identify the recipient. |
| [0x4c2c…00B8](https://eth.blockscout.com/address/0x4c2c0F0bB2631B02aC9299C59690914ee7A200B8) | Bridge | An explorer labels the address Bridge.xyz. A payment service can move money for a customer. |

## What the dates change

For A, the [300,000 USDC transfer](https://eth.blockscout.com/tx/0xfc6837a0b3d924ecff7bfd5e9704352f90dafa083219e4ce0261451164619cae) arrived on October 7, 2021. The [November 22 announcement](https://www.globenewswire.com/news-release/2021/11/22/2339278/0/en/C3-Protocol-raises-3-6m-for-cross-margining-layer-that-reimagines-collateral-management-across-blockchains-led-by-Arrington-Capital-and-Jump-Capital.html) listed Node Capital among the investors in a $3.6 million round. [Node's own account](https://node.capital/blog/combine-conquer/) followed on November 23. The October transfer was visible to an observer at the time. The public confirmation of Node's involvement came later.

For B, [the April 25 report](https://www.coindesk.com/business/2024/04/25/eigenlayer-powered-aligned-layer-raises-20m-to-make-zk-proofs-faster-cheaper-on-ethereum) described a $20 million Series A, which [Aligned also recorded](https://blog.alignedlayer.com/2024-by-numbers-the-aligned-recap/). I found five qualifying transfers through that date. None came from the address labeled [Bridge](https://www.bridge.xyz/). Its first two payments in this sample were [1,000 USDC on July 29, 2026](https://eth.blockscout.com/tx/0x85c5022453a583ffa839fcd4efb95f4cc2d6f3ffbb40361c5b75afefad6ef140) and [20,000 USDC on July 31](https://eth.blockscout.com/tx/0x70692df6367e36a30843bf4f1fc36440e038a5c25c5fb2f31fd342643e8146e5). I would leave Bridge off any investor list derived from those payments.

| Recipient | Through end of day UTC | USDC received | USDT received | Transfers from the paired address |
| --- | --- | ---: | ---: | ---: |
| A | Nov 22, 2021 | 2,300,000 | 490,000 | 1 |
| A | Dec 31, 2021 | 2,325,000 | 490,000 | 1 |
| B | Apr 25, 2024 | 1,700,310 | 0 | 0 |
| B | May 31, 2024 | 12,682,212 | 4,000,200 | 0 |
| B | Jul 31, 2026 | 20,530,164.477226 | 4,250,500 | 2 |

These are cumulative gross receipts on Ethereum, starting October 1, 2021 for A and April 1, 2024 for B. They include every qualifying inflow regardless of purpose. Funds can arrive later, move through other addresses or come back to the same address. These numbers cannot establish how much either firm raised or who controls a wallet.

## Replay the calculation

Run `python -B smart-money/replay.py` from this branch's root. [The script](replay.py) uses Python's standard library and the included [205 transfer records](events.csv). It requires no keys or network access.

I paged through Blockscout's inbound token transfers for [A](https://eth.blockscout.com/api/v2/addresses/0xAf0970A06BD17AD57f63d633be7f7039EB69Dc95/token-transfers?filter=to) and [B](https://eth.blockscout.com/api/v2/addresses/0xe53ec250fDF41e52d22fEF1f76DeE92A9377AC8f/token-transfers?filter=to) using each response's `next_page_params` until it was null. I kept events in the stated windows matching either the two token contracts or their tickers. Each row is keyed by transaction hash and log index. The `direct` flag equals 1 when the token log's sender matches the other address in that pair. You can check each match against the three transaction links above.

The script counts only the Ethereum contracts listed by [Circle](https://developers.circle.com/stablecoins/usdc-contract-addresses) and [Tether](https://tether.to/en/supported-protocols/), using six decimal places. Three other records from two contracts also used the USDC ticker. Summing by symbol would have added 439,315.9896 units to B's final USDC column. Those rows stay in the file so you can check the difference.
