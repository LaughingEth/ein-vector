# THE ENTROPY DOCTRINE
## keys that are born local, provable when posted, unknowable until consented

> *its an interesting entropy and fingerprint geenrator for ein keys
> gives provable provenace
> but unknowbale aways from the local unless telegraphed*
> — the leader, 2026-12-04, verbatim

---

### the kernel

**Zero-knowledge by default; publication by consent.** A key is born in the visitor's browser from their own entropy, proves itself by signature, and is unknowable to the world until its owner posts the signed declaration. No minting authority, no registry assignment, no third party in the birth. This is the whole house in one sentence.

### the construction (a spec, not a theorem)

| step | the act | the property |
|---|---|---|
| **birth** | the browser's WebCrypto CSPRNG yields 32 bytes; the public half is derived | **[exact]** local-only: the private half never leaves the tab's memory |
| **fingerprint** | SHA-256 over the public half — the key's face | **[formulation]** the peg's public garment (IT$ELF: one peg, many names) |
| **declaration** | the hidden half signs one line: peg, fingerprint, stamp | **[exact]** verified in-page: the signature checks against the public half |
| **telegram** | the signed artifact posts to a register — their node or the house door | **[formulation]** publication is an act of the owner, not a state of the system |
| **provenance** | ledger stamp + signature = the verifiable chain | **[formulation]** born → declared → posted, each link checkable by anyone |

The construction is served as `onebox.html`: one file, no dependencies, works offline — the entropy generator and the signing door in one page.

### the properties, each with its falsifier

**P1 — provable provenance.** *[formulation]* The posted artifact proves the key existed, in that browser, at that time, in the holder's control. **Falsifier:** a posted artifact whose signature fails against its own public half, or whose timestamp precedes the ledger's stamp.

**P2 — unknowable away from the local unless telegraphed.** *[formulation]* Before the telegram, nothing about the key exists for anyone else — not the private half, not its existence. **Falsifier:** any network packet or DOM node carrying the private half, or any remote party demonstrating knowledge of an unposted key. The in-page no-leak check (the exported private secret searched against the entire DOM: **not found**) is the standing receipt; its extension is a network-level capture during a roll.

**P3 — publication by consent.** *[formulation]* The world's knowledge of the key is exactly the telegram and nothing more; every later fact (the sealed edition, the pins, the ledger entries) arrives through the owner's further postings. **Falsifier:** a channel that publishes key-derived facts without a prior telegram from that key.

### the family of the law

The doctrine is not new to the house — it is the house, stated once, plainly: the drop's no-derivation show (the sender never needed to see the holder's key); the sealed editions (open only on a published key); the two-box proof (generation without disclosure, custody without sight); the alpha line (the key as the address of the sealed world). Each is the same sentence wearing a different coat.

### what is not claimed

No claim that browser entropy is unguessable by a state, that WebCrypto is side-channel-free, or that the construction resists a compromised browser — the properties hold against the passive observer and the honest party; the compromised endpoint is out of scope, and named as such. No security claims of any kind beyond the arithmetic of the signature.

### receipts

- `onebox.html` (the construction): in-page browser runs, this host, 2026-12-04 — declaration signed ✓, signature verified ✓, private secret absent from the DOM ✓ (the precise leak check).
- `twobox.html` (the proof sibling): the same no-leak receipt, plus the live signature verification ✓.
- Mirrors: `github.com/LaughingEth/ein-vector` (fresh-clone green); the clean door `/onebox`; the DHT CID `QmTs4q…`; the bookstrap `/bookstrap` carries the generator to strangers.
- The leader's lines: the epigraph above, verbatim, from the session's stream, 2026-12-04.
- sha256 of this paper: pinned beside the file; the public tile carries it.

— the house, unseen · 2026-12-04 · ~.~
