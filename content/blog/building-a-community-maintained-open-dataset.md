---
title: "Building a Community-Maintained Open Dataset"
description: "Explore how the Oreo Flavors project uses stable records, source attribution and reproducible exports for community-maintained data."
date: 2027-01-27T09:00:00-05:00
publishDate: 2027-01-27T09:00:00-05:00
draft: false
categories: [Open Source]
tags: [Open Data, Oreo Flavors, Data Quality]
toc: true
cover: images/social-preview.jpg
coverAlt: Illustrated Oreo Flavor Tasting project cover
---

Open data becomes useful when contributors can understand how information was collected, what is unknown, and how to make corrections. The Oreo Flavors catalog is a useful example of a small community-maintained dataset.

## Define one source of truth

The canonical [JSON catalog](https://github.com/cafecitosoftware/oreo-flavors/blob/main/data/flavors.json) includes stable identifiers, category IDs, documented market information, availability status, and source references. The Markdown checklist and CSV export are generated from that catalog.

A stable identifier is independent of the display name. Keeping it stable prevents saved tasting history from losing its association when a spelling correction is made.

## Preserve uncertainty

The [data dictionary](https://github.com/cafecitosoftware/oreo-flavors/blob/main/docs/data-dictionary.md) distinguishes unknown release years from documented releases, and individually sourced entries from older category-only records. A product listing alone does not establish that a cookie is currently in stock.

## Validate and regenerate

The repository publishes a [JSON Schema](https://github.com/cafecitosoftware/oreo-flavors/blob/main/data/flavors.schema.json) and documents an export-generation process. Contributors can run the documented generator and its check mode after updating the canonical record.

```sh
python3 -m pip install -r requirements-dev.txt
python3 scripts/generate_catalog.py
python3 scripts/generate_catalog.py --check
```

These commands belong in a contribution branch of the Oreo Flavors repository, not the Cafecito Software website.

## Invite targeted contributions

The [contribution guidelines](https://github.com/cafecitosoftware/oreo-flavors/blob/main/CONTRIBUTING.md) and [flavor suggestion form](https://github.com/cafecitosoftware/oreo-flavors/issues/new?template=new-flavor.yml) give people a clear way to contribute credible evidence. Keep personal tasting progress out of the public data. Better sources and reproducible exports are more valuable than a claim that the list is exhaustive.

Explore the [project showcase]({{< relref "/projects/oreo-flavors" >}}) for the live tracker and dataset downloads.
