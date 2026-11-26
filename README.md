# CustomerVoice — Voice-of-Customer Analytics

A proposed NLP workflow that turns customer reviews and support messages into product-specific issue summaries. It is intended for product managers and support analysts who need to identify recurring problems while retaining the messages that support each finding.

The main scenario is a periodic review of feedback for one product: group similar complaints, describe the underlying issues, and provide representative evidence for prioritization.

**Status: Concept — implementation is not included in this repository.** No ingestion connectors, clustering pipeline, dashboard, or generated analytics are available.

## Proposed Workflow

1. Import feedback with a message ID, timestamp, source, product identifier, and text. Remove direct identifiers before downstream analysis and flag missing product assignments.
2. Normalize text and identify duplicate or templated messages without discarding meaningful differences. Preserve links between normalized content and the original records.
3. Extract issue-bearing passages and group semantically related passages into candidate themes. Allow messages to contribute to more than one issue; retain unassigned passages for review.
4. Assign concise theme labels and produce a product-level summary with feedback volume, time coverage, representative excerpts, and unresolved ambiguities.
5. Let an analyst merge, split, or rename themes before using the summary for product decisions.

## Proposed Design

A compact batch pipeline would connect text preparation, passage embeddings, clustering, and evidence-based summarization. Passage-level analysis is proposed because one review can describe several unrelated problems. Sentiment would be an additional signal rather than a substitute for identifying the issue itself.

Each summary would retain source message IDs. Cluster size would describe observed feedback volume, not the share of all customers affected. Product and time comparisons would show their underlying message counts to avoid confusing collection changes with changes in customer experience.

## Illustrative Example

Invented feedback:

> “Search is fast, but my saved filters disappear when I reopen the app.”

The intended issue label is **Saved filters do not persist**. Its evidence would reference the message, the affected product, and the relevant passage. A broad “negative experience” label would lose the actionable detail.

## Scope & Limitations

The concept concerns analysis of supplied text exports, without live service integrations. Feedback is a self-selected sample. Similar wording does not always indicate the same cause, and sparse themes may be important despite low volume. Language coverage, summarization fidelity, and access rules would require explicit decisions before implementation.
