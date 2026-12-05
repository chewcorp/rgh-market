---
type: concept
title: Highlight Saturation and De-Emphasis
description: >
  Limit visual highlights to a small percentage of a document or chart, 
  using de-emphasis of background elements to create high-utility contrast.
sources:
  - title: "Storytelling with Data: A Data Visualization Guide for Business Professionals"
    resource: "Storytelling with Data (Cole Nussbaumer Knaflic), ch. 5"
---

Visual contrast is a powerful mechanism for directing a reader's attention using [preattentive attributes](preattentive-attributes-for-rapid-visual-perception.md). However, contrast is a finite resource. If too many elements are highlighted, the visual field becomes cluttered, and the highlighting effect is lost.

### The Highlight Saturation Limit (The 10% Rule)

As a rule of thumb (derived from Lidwell, Holden, and Butler's *Universal Principles of Design*), **highlight at most 10% of the visual space**. Highlighting more than this threshold dilutes the contrast and forces the reader to perform a slow, conscious search to find the key takeaways.

Common highlighting techniques include:
- **Bold**: The most effective technique because it stands out clearly while adding minimal noise.
- **Color**: Highly effective when used sparingly and consistently (see [consistent visual encoding across a document](consistent-visual-encoding-across-a-document.md)).
- **Size**: Signals importance by drawing the eye first.
- **Italics**: Stand out less than bold and degrade legibility, so they should be used with caution.
- **Underlining**: Adds considerable noise and reduces the legibility of characters (especially descending letters like *p, q, y*); it should generally be avoided.

These attributes can be layered (e.g., making a key label both orange and bold) to draw strong, immediate focus.

### De-Emphasis of Non-Message Elements

A common mistake is trying to make something stand out by only adding stronger, brighter highlights. An equally powerful approach is **de-emphasis**: pushing necessary-but-non-message-impacting elements into the background.

- **Use Light Grey**: Gridlines, borders, axis labels, and non-focal data series should be rendered in light grey. This keeps the context present for interpretation while allowing the active data to pop.
- **Eliminate Clutter**: Every line, label, and grid marker must justify its existence. Ask: "Would eliminating this change anything?" If not, remove it (see [gestalt principles for visual grouping](gestalt-principles-for-visual-grouping.md)).
- **Round Numeric Precision**: Extraneous decimal points on large numbers or counts of discrete items (e.g. people) add visual noise. Rounding numbers to the appropriate level of precision simplifies cognitive processing.

By de-emphasizing the background, you create contrast through subtraction rather than addition, reducing the reader's cognitive load.
