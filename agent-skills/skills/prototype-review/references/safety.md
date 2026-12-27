# Stop conditions and scope of standards

## Start with consequences

List the user, bystanders, service person, normal use, misuse and a single plausible fault. Name the energy source, exposed path, possible injury, means of prevention, residual risk and who can verify the safeguard. Prefer removing the hazard. Check physical protection independently of firmware. Keep emergency isolation and unexpected restart distinct from a normal stop command.

- **Unknown ratings or multiple feeds.** Keep the prototype disconnected. Review returns, polarity, current, voltage, stored energy and source selection on paper. Do not infer protection from a USB connector.
- **Mains, heat, dangerous current or exposed conductors.** Stay clear. Refer isolation, inspection and testing to a qualified person. Represent the function with an abstract signal in a simulation. See [HSE electrical guidance](https://www.hse.gov.uk/electricity/faq.htm).
- **Cells and charging.** Exclude loose cells and charger design from the exercise. Assess pack, charger, protection, enclosure and faults together with a qualified reviewer. See the [CPSC loose-cell warning](https://www.cpsc.gov/Newsroom/News-Releases/2021/CPSC-Issues-Consumer-Safety-Warning-Serious-Injury-or-Death-Can-Occur-if-Lithium-Ion-Battery-Cells-Are-Separated-from-Battery-Packs-and-Used-to-Power-Devices).
- **Powered motion.** Keep the mechanism unpowered. Replace it with a drawing or a manual pointer free of pinch points. Review trapped energy, guarding, accessible gaps and how to stop and prevent restart with a competent specialist. See [HSE machinery guidance](https://www.hse.gov.uk/work-equipment-machinery/introduction.htm).
- **Children, safety functions, vehicles or medical use.** Keep any experiment separate from the real use. Use paper or software only. Escalate foreseeable misuse and product-specific rules. A device that protects a person needs a separate safety case.

## Classify before citing

These are starting points for a scope investigation. Check the intended function, environment, market, applicable law, current national adoption, edition, amendments and relevant particular standards. A public abstract supports a scope statement only. Obtain the applicable text and a qualified assessment for a conformity decision. A component approval does not by itself cover a finished assembly.

| Question | Starting source | Evidence still needed |
| --- | --- | --- |
| Audio, video or information equipment? | [IEC 62368-1:2023](https://webstore.iec.ch/en/publication/69308) | Energy classification, safeguards and applicable edition |
| Electrical measurement, control or lab equipment? | [IEC 61010-1](https://webstore.iec.ch/en/publication/59769) | Intended use, inputs, environment and applicable particular parts |
| Is this machinery? | [ISO 12100](https://www.iso.org/standard/12100) | Hazard analysis, risk reduction and machine-specific requirements |
| Portable sealed lithium cells or batteries? | [IEC 62133-2](https://webstore.iec.ch/en/publication/70017) | Exact battery documentation and separate end-product assessment |
| Radio equipment for an EU market? | [Directive 2014/53/EU](https://eur-lex.europa.eu/eli/dir/2014/53/oj/eng) | Current consolidated law, intended bands, antenna, integration and assessment route |
| A US radio-frequency device? | [47 CFR §15.1, 2025 scope](https://www.govinfo.gov/content/pkg/CFR-2025-title47-vol1/xhtml/CFR-2025-title47-vol1-sec15-1.html) | Check [current Part 15](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15), device class and applicable authorisation |

Check electromagnetic compatibility, exposure, accessibility, privacy, software updates and environmental obligations separately where relevant. If the market is unspecified, ask before giving jurisdiction-specific advice. For another market, consult its own regulators. Record what is unknown. Never infer compliance, an ingress rating or permission to sell from a tutorial.
