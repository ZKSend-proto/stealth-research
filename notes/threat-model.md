# Threat model

## What we hide
- Link between payer and recipient (sender doesn't know recipient's main address)
- Link between multiple incoming payments to the same recipient
- Recipient's identity from passive on-chain observers

## What we don't hide
- Amounts (visible in the transfer)
- Timing (visible at block level)
- Network metadata (IP of the broadcasting node)

For stronger guarantees → use a privacy-preserving RPC or Tor.
