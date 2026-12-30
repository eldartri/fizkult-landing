---
name: late-added-source-has-invented-authors-and-title
description: Источник, дописанный после red-team, несёт верные числа и PMID, но выдуманные фамилии соавторов и название статьи
metadata:
  type: feedback
---

30.12.2026, zony-moshchnosti: Mieras 2014 и Jeffries 2019 дописаны после red-team. Числа, журнал и PMID верны, а соавторы («Хейбо и Маккалл» вместо Heesch, Slivka; «Симмонс» вместо Galna) и оба английских названия сочинены. Досье 37-src.md содержало правильные authorString и title.

**Why:** сверка «чисел с досье» этого не видит, а выдуманная библиография убивает доверие ко всей странице.

**How to apply:** у каждого нового или изменённого источника сверять authorString и title из JSON досье (или Europe PMC) посимвольно, не только числа. Связано: [[claimed-fix-is-grepped-on-disk]].
