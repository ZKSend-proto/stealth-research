# SDK surface sketch

```ts
import { generateMetaKey, deriveStealthSender, recoverStealth } from '@zksend/stealth-sdk';

const meta = generateMetaKey();
const { stealthPub, ephPub } = deriveStealthSender(metaPub);
const rec = recoverStealth(meta.scalar, meta.pub, ephPub);
```

Keep the surface tiny. No client class, no lifecycle. Just functions.
