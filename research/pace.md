# What makes a build move faster?

The decision is how soon we can put an **accepted change** in someone's hands. Sometimes it takes a faster shop. Often it takes a drawing, a decision maker and a test fixture ready for the same shift.

## How a local network changes the work

Public accounts reviewed 14 December 2026. These reports describe organizations, particular builds and supplier services. They do not establish a national development rate. The recommendations below are our interpretations.

| Observation | Transferable choice | Condition that breaks it |
|---|---|---|
| [Shenzhen's report from Huaqiangbei](https://www.sz.gov.cn/cn/xxgk/zfxxgj/gqdt/content/post_12974715.html) describes small teams finding parts, using nearby shops for samples and pilot lots and consolidating shipments locally. One maker described substantial variation by project. | Put the buyer, fabricator, reviewer and the mating part in the same decision loop. If remote, share one controlled drawing and agree when the reviewer will be online with a measuring setup ready. | A market find without identity or repeatable supply can inform a mockup while leaving production sourcing unresolved. Published best cases are unsuitable as default delivery promises. |
| [Reporting from Nanshan](https://fgw.sz.gov.cn/ztzl/qtztzl/szscjmyjjfzzhfwpt/xwzl/content/post_12919015.html) links proximity to rapid feedback between product definition, suppliers and users while distinguishing long-term technical research. | Send one decisive question to the shop, put the resulting sample in front of the intended user and return a marked finding before the next change. | Repeating fast iterations on an unrepresentative proxy provides little information. Preserve long-duration reliability work. |
| Volkswagen's [early supplier involvement in Hefei](https://www.volkswagen-group.com/en/press-releases/volkswagen-group-brings-products-to-market-faster-in-china-development-time-reduced-by-around-30-percent-16161) and [local test workshops](https://www.volkswagen-group.com/en/press-releases/test-center-complete-volkswagen-group-now-able-to-fully-develop-and-validate-products-in-china-for-china-20009) bring procurement, engineering, testing and approval closer together. The claimed time saving is Volkswagen's. | Invite the supplier to question a costly tolerance before freezing the drawing. Put the authority to disposition the change and the evidence needed to do so in the handoff. | An approval delegated without a limit can silently change the product. State what the shop may adjust and what needs a new sign-off. |
| [Bambu Lab's quality account](https://blog.bambulab.com/quality-assurance-and-operations-update/) describes printers that passed an alignment check before shipment and later exhibited damage. It discusses changes to the base mold and packing. | Follow a serialized unit through packing, transport, unpacking and use. Inspect the same feature at both ends. | A hand-carried sample bypasses the exposure the packaging must survive. The manufacturer's account alone cannot establish a general field failure rate. |

## What goes wrong in practice

Read the [participant logs from Shenzhen and Dongguan](shenzhen-builds.md) for a cable shortage, Sunday assembly rework, different sample and production processes, an ambiguous board build and a mold correction. The [order workflow notes](assembly-services.md) document where supplier clocks start, why an approved purchase may still wait and how a line can disappear from an assembly order.

[Anna Shedletsky's build definitions](https://instrumental.com/build-better-handbook/evt-dvt-pvt) explain why teams using the same build name can expect different evidence. Agree in advance whether a run is meant to prove a mechanism, confirm one production design or demonstrate sustained good output. The maturity questions are useful outside consumer electronics. The acronyms and lot sizes are optional.

## Measurements worth keeping

For a repeated workflow, compare like revisions and quantities. Record elapsed time from issue to decision, from release to first accepted article, and to the first accepted lot. Attribute waiting to a specific dependency such as file clarification, kitting, machine queue, review or pickup. Count unique starts, first-pass acceptances, reworked acceptances and outstanding holds separately. Track which defects return after shipment. A rush that saves machine hours but misses the same van buys no earlier delivery.

**Limits.** A shop's public workflow is evidence of its stated process. Confirm current terms for the actual quote. The worked scenarios in the skills are original teaching examples. No real supplier order, factory visit or production qualification was conducted for this library.
