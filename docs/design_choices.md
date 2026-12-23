# Design choices and trade-offs

| Choice | Why | What it costs |
|---|---|---|
| **The script checks; it does not research** | Every row can be traced to a link and a decision | The reading has to be done separately, by a person or by an assistant following `agent/weekly_run.md` |
| **Raw file has a row per source; clean file has a row per event** | A conflict is invisible if only one version is kept | Two files to understand instead of one |
| **Event ids are typed by hand** | Matching by name and date would merge different deals by mistake | The right id must be reused. The script warns about likely duplicates |
| **Conflicts are kept, not settled** | Picking one hides doubt | Some money is left out of the totals and shown beside them |
| **No currency conversion** | Any chosen rate or date would be one more unsourced number | Totals are per currency |
| **Mixed equity and grant money is never added to equity** | QuBeats' $15M includes a grant. Adding both would count it twice | The seed total looks smaller than the headlines |
| **Loans and convertible notes have their own label, `debt`** | They were being shown as mixed equity and grant money, which was wrong | One more label to choose. Only equity is added up |
| **Companies that also do computing are counted in full and named** | Leaving some out and not others was uneven, and none publishes the split | Sensing totals are overstated by an unknown amount |
| **Counts, not a weighted score** | A score of 72 would hide which points are unknown | No single ranking. The "can't tell" column has to be read |
| **"Must-pass" points are shown separately** | A company in the wrong country or stage is out, however many other points fit | Which points count is a judgement. They can be changed in the thesis file |
| **"Deployed" needs more than the seller's word** | Sellers use the word loosely | Some truly deployed items may be labelled product |
| **Exits measured two ways** | Founding date shows how long the science took. First investment shows how long an investor waited | First investment dates are often not public, so many say "can't tell" |
| **Conclusions sit in the settings file, and each must be challenged** | The script complains if one is not | It checks that a challenge exists, not that it is a good one |
| **Verdicts are only ever added** | It shows when and why a view changed | The file grows. The latest one counts |
| **Unapproved sectors refuse to run** | It enforces a review step between sectors | One extra edit before each new sector |
| **The map is repeated without the biggest companies** | A total can hide one company | More tables to read |
| **Marks and challenges need an opened page** | Search extracts can mislead | Some useful sources are left out because they block reading |
| **A search that found nothing may cite its search terms** | Linking an unrelated page would look like proof that nothing exists | It shows what was searched, not that nothing exists |
| **A run is split into four passes** | One long run left some conclusions untested | The owner has to say "continue" three times |
| **A private thesis lives outside the repository** | It cannot be uploaded by accident | One extra option to remember |
| **CSV and text files, no database or packages** | Opens in Excel, and every change shows up in GitHub | Would get awkward beyond a few thousand rows |

## Mistakes found and fixed
- **One company hid inside a total.** Timing looked like the best-funded use case until the deals were listed one by one. CQMTEK was at least $85M of $102M+. The stage map now repeats itself without named companies.
- **Search extracts were trusted too early.** Opening every page showed that an Indian clock startup had been missed, and that PrenishQ's named "users" were only intended ones. Marks can no longer rest on an unopened page.
- **"Not published" was claimed too soon.** PrenishQ's specifications were on its own product pages, not in the news coverage. The same mistake was made with AugSense, whose own site names a Rydberg receiver as its quantum part. Company pages are now checked first.
- **The settings reader changed `C1` to `c1`,** so nothing matched. Small tests passed; running the real data showed it. A test now runs the real data.
- **The first stage map added 2018 rounds to 2026 rounds.** The map now starts from a date in the settings file.
- **A published sea trial was missed.** The first unattended run found Q-CTRL's gravity-navigation trial at sea, which the earlier report had missed. The report has been corrected.
