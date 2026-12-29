---
title: "Exploring the World of Oreo Flavors with Python"
description: "Analyze the community-maintained Oreo Flavors catalog with Python and interpret category counts and missing release years."
date: 2027-01-06T09:00:00-05:00
publishDate: 2027-01-06T09:00:00-05:00
draft: false
categories: [Data Engineering]
tags: [Python, Open Data, Oreo Flavors]
toc: true
cover: images/social-preview.jpg
coverAlt: Illustrated Oreo Flavor Tasting project cover
---

Cookie varieties make an approachable dataset for practicing data exploration. Rather than treat a list of flavors as an exhaustive product registry, we can use it as a documented snapshot of a community-maintained catalog.

## Download the data

Download the raw [JSON catalog](https://raw.githubusercontent.com/cafecitosoftware/oreo-flavors/main/data/flavors.json) as `flavors.json`. The repository also provides a [CSV export](https://github.com/cafecitosoftware/oreo-flavors/blob/main/data/flavors.csv) and a [Kaggle distribution](https://www.kaggle.com/datasets/bertcafecito/oreo-flavors). GitHub is the canonical source.

The JSON has three root fields: a schema version, category records, and flavor records. Each record has a stable ID, name, category, market details when known, and evidence references.

## Count flavors by category

This example uses only the Python standard library. Run the script from the directory containing the downloaded JSON.

```python
import json
from collections import Counter
from pathlib import Path

catalog = json.loads(Path("flavors.json").read_text(encoding="utf-8"))
flavors = catalog["flavors"]
categories = {row["id"]: row["title"] for row in catalog["categories"]}

for category_id, count in Counter(row["category"] for row in flavors).most_common():
    print(f"{categories[category_id]}: {count}")

unknown_year = sum(row["release_year"] is None for row in flavors)
print(f"Records without a documented release year: {unknown_year}")
```

The output counts catalog entries, not product sales or all flavors ever released. It also counts records with undocumented release years without replacing unknown values by guesses.

## Ask better questions

Try grouping records by market, checking which records have individually scoped evidence, or comparing documented release years. The [data dictionary](https://github.com/cafecitosoftware/oreo-flavors/blob/main/docs/data-dictionary.md) explains the fields and why a release year may refer to a rerelease.

Avoid interpreting an unknown availability status as discontinued or available. Unknown information is part of the data, not a reason to fabricate values.

## Explore the project

The [Oreo Flavors project]({{< relref "/projects/oreo-flavors" >}}) links to the live tasting checklist, open data, and contribution instructions. Contributions with credible flavor-specific sources help make future analyses more reliable.
