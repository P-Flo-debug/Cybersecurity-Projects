# Digital Forensics: Enron Email Analysis (Kenneth Lay Corpus)

## Objective
The goal of this investigation was to utilize **Autopsy 4.22.1** to analyze the email communications of Kenneth Lay (former Enron CEO) to look for messages about his stock sales, declining company morale, and how he presented Enron's condition as it collapsed.

## Methodology
1. **Data Acquisition:** Imported the `Kenneth Lay.pst` logical data source into Autopsy.
2. **Analysis:** Configured ingest modules to process metadata and index the content of 9,991 email messages.
3. **Investigation:** Performed targeted keyword searches for terms including `trade`, `trading`, `stocks`, and `money`, which contributed to more than 25,000 keyword hits to narrow down.
4. **Filtering:** Narrowed messages by keyword, sender, and date range to find conversations connected to the scandal.

## Key Findings
* **Outside Criticism:** Found an email from a member of the public urging Lay to donate the more than $100 million the writer said he made selling Enron stock. The writer also pointed to news reports that he was encouraging employees to keep investing while he sold.
* **Internal Morale:** Found an email from an employee writing directly to Lay about falling morale and coworkers who seemed to be giving up.
* **Limits of the Evidence:** These emails show how an employee and the public saw the situation. They do not show technical accounting decisions or prove insider trading on their own.

## Follow-Up Review (December 2026)
The .pst file was reviewed again with a [Python script](./count_letters.py), written with help from an AI assistant. The donation email turned out to be part of a mass letter campaign:
* 1,131 nearly identical copies, sent within about 20 hours and dated January 30, 2002 (UTC).
* All of them were in the Deleted Items folder.

## Next Steps
* Expand the keyword list with terms such as `morale`, `whistleblower`, `stress`, `bankruptcy`, and `debt`.

## Deliverables
* **[Analysis Report](./Enron_Forensics_Analysis_Report.pdf)**

## Data Source
EDRM Enron Email Data Set, produced by [ZL Technologies, Inc.](http://www.zlti.com), licensed under [Creative Commons Attribution 3.0 United States](http://creativecommons.org/licenses/by/3.0/us/).
