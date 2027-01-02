# AI citation audit sheet

Article: https://www.seohack.info/ai-citation-audit/
Date: 2027-01-02

Run the same 30 questions on each surface, record every run separately, and do not overwrite earlier runs. Note the exact cited URL, its position, whether the brand is mentioned, and which competitors appear.

## CSV header

```csv
date,surface,question_id,bucket,run,cited_url,position,mention,competitors,notes
```

Example row:

```csv
2027-01-02,ChatGPT,B1,brand,1,https://example.com/page,2,yes,Competitor A; Competitor B,Replace with observed result
```

## Query template: 5 buckets x 6 questions = 30

Replace bracketed terms with your brand, category, competitors and buyer problems before the first run, then keep wording stable across runs.

### Bucket 1: brand

1. B1 - What is [brand] and who is it for?
2. B2 - Is [brand] legit / trustworthy?
3. B3 - What does [brand] cost?
4. B4 - What are the pros and cons of [brand]?
5. B5 - What do reviews say about [brand]?
6. B6 - How do I contact / get started with [brand]?

### Bucket 2: category

1. C1 - What are the best [category] tools/services?
2. C2 - Which [category] is best for [audience]?
3. C3 - What should I look for in a [category]?
4. C4 - What are the top [category] options in [year]?
5. C5 - Which [category] providers are most cited/recommended?
6. C6 - What is the best free/cheap [category]?

### Bucket 3: comparison

1. V1 - [Brand] vs [competitor A]: which is better?
2. V2 - [Brand] vs [competitor B]: which is better?
3. V3 - What are the best alternatives to [competitor A]?
4. V4 - What are the best alternatives to [brand]?
5. V5 - [Competitor A] vs [competitor B] vs [brand]
6. V6 - Which is better for [use case]: [brand] or [competitor A]?

### Bucket 4: problem / how-to

1. P1 - How do I solve [core problem]?
2. P2 - Why does [core problem] happen?
3. P3 - What is the fastest way to [desired outcome]?
4. P4 - How do I [task] without [constraint]?
5. P5 - What mistakes cause [core problem]?
6. P6 - Step-by-step: how to [task]

### Bucket 5: buying / pricing

1. Y1 - How much does [category] cost?
2. Y2 - What is a fair price for [service/product]?
3. Y3 - Is [brand] worth the price?
4. Y4 - What is included in [brand] pricing/plans?
5. Y5 - Which [category] gives best value for [budget]?
6. Y6 - Where can I buy/get [product/service]?
