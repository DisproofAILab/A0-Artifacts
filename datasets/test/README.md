# KF42 benchmark

KF42 contains 42 reference cases and 212 reference routes. The
[case index](index.json) lists each Answerbook, its SHA-256 and its route count.
Test P032, Training, and Validation fall outside this package.

On **2026-11-28**, public sources supplied exact, hash-matching PDFs for 70
of the 84 paper roles. Both PDFs were available for **28 cases**. Each of
the other **14 cases** has a verified public reference PDF and still needs
the exact target PDF. The 28 complete pairs passed Grader workspace
preparation and validation with a synthetic report and grade. They cover
136 of 212 reference routes, including 41 of 81 Critical routes. Report scores
on this subset as 28-case results.

## Paper sources and omitted materials

The [paper-source manifest](paper-sources.json) lists the target
(`audited_paper`) and the attack or supporting paper (`reference_paper`).
For each paper, it records a source link and the SHA-256 of the frozen PDF.
It also lists bundled OCR, assets and code. To fetch an exact PDF from a
public archive, use the member listed under `pdf.verified_archive`.
A publisher link may lead to different bytes, including a copy of the same
edition with a different download footer. Check the PDF hash before grading.

Files ending in `.omitted.md` sit next to where the corresponding OCR or
asset would appear. Each records the reason for omission and where to look
for the original material. These notes contain no paper content and serve
only as source pointers. The Grader uses listed materials and supplied PDFs.

Paths in the paper-source manifest are relative to `datasets/test/`.
Links in an Answerbook or evidence file are relative to that file. A
`pdf_page` field identifies the one-based PDF page. An OCR line number
locates the research transcript. Use the [Grader guide](../../grader/README.md)
to prepare a workspace. See the [third-party notices](../../NOTICE.md)
for the terms on bundled material.

## KF42 case status

**Ready** means the checked public sources supplied both exact PDFs.
**Blocked on target** means the current Grader requires the exact target
PDF before it can prepare a workspace. The watermark tag identifies an
institutional download footer on the frozen copy. A fresh download of the
same edition can have a different hash.

| Case | Case ID and Answerbook | Public Grader status | Materials |
| --- | --- | --- | --- |
| P002 | [`paper_0318835ef3051d84`](answerbook/paper_0318835ef3051d84.json) | Ready | [Files](papers/paper_0318835ef3051d84/) |
| P003 | [`paper_060e4fd1395b6ece`](answerbook/paper_060e4fd1395b6ece.json) | Ready | [Files](papers/paper_060e4fd1395b6ece/) |
| P004 | [`paper_0897f5827bb7d9bc`](answerbook/paper_0897f5827bb7d9bc.json) | Blocked on target | [Files](papers/paper_0897f5827bb7d9bc/) |
| P005 | [`paper_08eb65e7baba326a`](answerbook/paper_08eb65e7baba326a.json) | Ready | [Files](papers/paper_08eb65e7baba326a/) |
| P006 | [`paper_0a88b3fe9529ceae`](answerbook/paper_0a88b3fe9529ceae.json) | Ready | [Files](papers/paper_0a88b3fe9529ceae/) |
| P007 | [`paper_1091211b316289bb`](answerbook/paper_1091211b316289bb.json) | Blocked on target | [Files](papers/paper_1091211b316289bb/) |
| P008 | [`paper_227489a58a8df9e7`](answerbook/paper_227489a58a8df9e7.json) | Blocked on target | [Files](papers/paper_227489a58a8df9e7/) |
| P009 | [`paper_22d28fc3a00d5498`](answerbook/paper_22d28fc3a00d5498.json) | Ready | [Files](papers/paper_22d28fc3a00d5498/) |
| P010 | [`paper_278a04dcf01b13b2`](answerbook/paper_278a04dcf01b13b2.json) | Ready | [Files](papers/paper_278a04dcf01b13b2/) |
| P011 | [`paper_2a4b7a75fe0fee74`](answerbook/paper_2a4b7a75fe0fee74.json) | Ready | [Files](papers/paper_2a4b7a75fe0fee74/) |
| P012 | [`paper_2d80aee4085f2f30`](answerbook/paper_2d80aee4085f2f30.json) | Blocked on target (institutional watermark) | [Files](papers/paper_2d80aee4085f2f30/) |
| P013 | [`paper_31d992dd0e59f601`](answerbook/paper_31d992dd0e59f601.json) | Blocked on target (institutional watermark) | [Files](papers/paper_31d992dd0e59f601/) |
| P014 | [`paper_369b6e122127c051`](answerbook/paper_369b6e122127c051.json) | Ready | [Files](papers/paper_369b6e122127c051/) |
| P015 | [`paper_39104ce70f50024d`](answerbook/paper_39104ce70f50024d.json) | Ready | [Files](papers/paper_39104ce70f50024d/) |
| P016 | [`paper_3a101d4173a26f2d`](answerbook/paper_3a101d4173a26f2d.json) | Ready | [Files](papers/paper_3a101d4173a26f2d/) |
| P018 | [`paper_5ca3c90107cbcb4c`](answerbook/paper_5ca3c90107cbcb4c.json) | Ready | [Files](papers/paper_5ca3c90107cbcb4c/) |
| P019 | [`paper_634f36ad6897737e`](answerbook/paper_634f36ad6897737e.json) | Blocked on target (institutional watermark) | [Files](papers/paper_634f36ad6897737e/) |
| P020 | [`paper_7495f214eb3089d1`](answerbook/paper_7495f214eb3089d1.json) | Ready | [Files](papers/paper_7495f214eb3089d1/) |
| P021 | [`paper_7d10495022a0db1b`](answerbook/paper_7d10495022a0db1b.json) | Ready | [Files](papers/paper_7d10495022a0db1b/) |
| P022 | [`paper_7d854ba068e95104`](answerbook/paper_7d854ba068e95104.json) | Ready | [Files](papers/paper_7d854ba068e95104/) |
| P023 | [`paper_80dd115dfaa8dd58`](answerbook/paper_80dd115dfaa8dd58.json) | Ready | [Files](papers/paper_80dd115dfaa8dd58/) |
| P024 | [`paper_8128a3346e424426`](answerbook/paper_8128a3346e424426.json) | Ready | [Files](papers/paper_8128a3346e424426/) |
| P025 | [`paper_827cec0560520b78`](answerbook/paper_827cec0560520b78.json) | Ready | [Files](papers/paper_827cec0560520b78/) |
| P026 | [`paper_8b279a5bd3fcd639`](answerbook/paper_8b279a5bd3fcd639.json) | Ready | [Files](papers/paper_8b279a5bd3fcd639/) |
| P027 | [`paper_96e2657d97c61231`](answerbook/paper_96e2657d97c61231.json) | Blocked on target | [Files](papers/paper_96e2657d97c61231/) |
| P028 | [`paper_97afb0c80a3e8ae6`](answerbook/paper_97afb0c80a3e8ae6.json) | Ready | [Files](papers/paper_97afb0c80a3e8ae6/) |
| P029 | [`paper_98200ddb6192ce53`](answerbook/paper_98200ddb6192ce53.json) | Ready | [Files](papers/paper_98200ddb6192ce53/) |
| P030 | [`paper_a66e58f73a65d0c8`](answerbook/paper_a66e58f73a65d0c8.json) | Ready | [Files](papers/paper_a66e58f73a65d0c8/) |
| P031 | [`paper_aa1cb4adf7f609df`](answerbook/paper_aa1cb4adf7f609df.json) | Blocked on target (institutional watermark) | [Files](papers/paper_aa1cb4adf7f609df/) |
| P033 | [`paper_b222e0f2598dad69`](answerbook/paper_b222e0f2598dad69.json) | Blocked on target | [Files](papers/paper_b222e0f2598dad69/) |
| P034 | [`paper_b2bd7bc433faca34`](answerbook/paper_b2bd7bc433faca34.json) | Ready | [Files](papers/paper_b2bd7bc433faca34/) |
| P035 | [`paper_ca971e1eb065d378`](answerbook/paper_ca971e1eb065d378.json) | Blocked on target | [Files](papers/paper_ca971e1eb065d378/) |
| P036 | [`paper_cd2fe58527dee924`](answerbook/paper_cd2fe58527dee924.json) | Ready | [Files](papers/paper_cd2fe58527dee924/) |
| P037 | [`paper_db72bfcf68fc9dc6`](answerbook/paper_db72bfcf68fc9dc6.json) | Ready | [Files](papers/paper_db72bfcf68fc9dc6/) |
| P038 | [`paper_dd02981fac5e217b`](answerbook/paper_dd02981fac5e217b.json) | Blocked on target (institutional watermark) | [Files](papers/paper_dd02981fac5e217b/) |
| P039 | [`paper_e56add72e36ad0c3`](answerbook/paper_e56add72e36ad0c3.json) | Blocked on target | [Files](papers/paper_e56add72e36ad0c3/) |
| P040 | [`paper_e6166aefda93e33c`](answerbook/paper_e6166aefda93e33c.json) | Blocked on target (institutional watermark) | [Files](papers/paper_e6166aefda93e33c/) |
| P041 | [`paper_f0daba7b97fc92a9`](answerbook/paper_f0daba7b97fc92a9.json) | Ready | [Files](papers/paper_f0daba7b97fc92a9/) |
| P042 | [`paper_f996ba8a359dc47e`](answerbook/paper_f996ba8a359dc47e.json) | Ready | [Files](papers/paper_f996ba8a359dc47e/) |
| P043 | [`paper_fbb4eb64d947b081`](answerbook/paper_fbb4eb64d947b081.json) | Ready | [Files](papers/paper_fbb4eb64d947b081/) |
| P044 | [`paper_fd864de9981a183d`](answerbook/paper_fd864de9981a183d.json) | Blocked on target (institutional watermark) | [Files](papers/paper_fd864de9981a183d/) |
| P045 | [`paper_fdbfddeff4349bfb`](answerbook/paper_fdbfddeff4349bfb.json) | Ready | [Files](papers/paper_fdbfddeff4349bfb/) |
