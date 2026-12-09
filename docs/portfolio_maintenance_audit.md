# Portfolio maintenance audit — 9 December 2026

This document records **limited** checks of repositories accessible through the linked GitHub app, not a penetration test, exhaustive secret scan, or a license clearance.

## Public repository checks
- Current default-branch file lists were inspected across 14 account repositories.
- README text and referenced figure paths were reviewed for the six financial/analytics portfolio repositories; their advertised figures exist in default-branch trees.
- The following CI runs already reported success on their last available workflows: ESG Endowment, Nikkei QRM, Portfolio Theory, Metrocar and the private TravelTide/Netflix/Managerial Cost/Stock Listings repositories. A successful CI run only covers the tested functions, not all analytical claims.
- WACC had no workflow before this audit; a simple Python scenario-check test and plotting smoke test were added. It does not validate original vendor data, valuation assumptions, or economic accuracy.
- Glowbox has a reproducibility script but no GitHub Actions workflow; end-to-end testing against original source is not assured.

## Specific issues and publication controls
- **Metrocar (public):** SECURITY.md records that an earlier Word document included a database credential. It was removed from the current branch; prior Git history may still expose it. The credential should be revoked/rotated and historical commits assessed. Do not equate current-branch cleanup with credential remediation.
- **TravelTide (private):** cohort.csv remains a user-level source export with demographic/session information. Do not change visibility to public without checking publication rights, anonymization and notebook outputs.
- **ESG Endowment / Nikkei / WACC / Portfolio Theory:** LSEG and co-author publication rules require review. The README documents group attribution and licensed market data constraints.
- **European Unemployment (private):** a map-render workflow failed on 7 Dec 2026 because an otherwise successful map build attempted to push to main after a concurrent remote update. The workflow was changed to produce an Actions artifact instead; this does not add binaries to the default branch.
- **Semperit-AG-2024 (public):** Git tree endpoint returned an empty repository. A recruiter opening an empty public repo may see no substantive work.
- **Netflix:** original local FMP API credentials were reported in coursework scripts/Rhistory; cleaned published branch excludes the key, but rotation is still required if the key remained valid.
- **NVIDIA:** README is short and files lack typical extensions. Manual code review, source attribution and a reproducible example would improve it.

## Audit boundaries

Only current default-branch paths and selected README/workflow files were inspected, plus one CI failure log. **Historical blobs, notebook outputs, PDFs/binaries, third-party forks, provider license agreements and credential validity were not comprehensively reviewed.** Security and publication clearance remain open where noted.

Do not put private tokens into GitHub issues/PRs. Prefer revoking leaked credentials first; GitHub's sensitive-data cleanup procedure is a separate task requiring careful historical rewrite.
