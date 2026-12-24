---
description: "Berners-Lee’s CERN proposal shows how a familiar document can lead readers to an unfamiliar index term or dependency. It makes a case for shared navigation but leaves common editing optional."
source: https://www.w3.org/History/1989/proposal.html
captured: "2026-12-24"
capture: html-body
capture_scope: full-source
genre: design-proposal
snapshot_sha256: 900a9663b821a99cb513f0fc532f4c7a99c3c665afa49d46abc79d8efd808b29
ingested: "2026-12-24"
occasion: "Why use hypertext, and a shared wiki in particular, in addition to search and indexes for access to accumulated knowledge in open-ended work?"
type: types/ingest-report.md
domains: [CERN, Enquire, distributed hypertext, hypertext gateways]
tags: [links, document-system]
---

# Ingest: Information Management: A Proposal

## Classification

The [1989 proposal](https://www.w3.org/History/1989/proposal.html), redistributed in 1990, asks CERN management to sponsor a distributed hypertext project. Author: Tim Berners-Lee built Enquire and used it to track people, equipment and software at CERN. He distinguishes that experience from what he expects a larger system to achieve.

## Summary

At CERN, staff turnover could leave technical details on record but practically lost. A change to one device could require tracing dependencies across groups that the management hierarchy kept separate. Berners-Lee proposes linking notes about people, projects, equipment and documents by relations such as use and dependence. Readers could also reach a concept through a familiar document without guessing the keyword another person chose. To make the system useful from the start, he proposes a common interface between browsers and servers, with gateways that expose existing databases as linked views without copying their contents or replacing their editing tools.

## Quotes

No source quotes have been retained yet.

## Connections Found

[Link-following and search impose different metadata requirements](../theory/link-following-and-search-impose-different-metadata-requirements.md) explains how readers choose among destinations once they see a link or search result. The CERN proposal adds an earlier problem: how does a reader discover what to search for? Making an index term reachable from a known document lets one contributor’s classification supply another reader’s next query. The proposal also supplies a counterexample to the assumption that sharing those routes requires a shared editor: a gateway can generate links from records maintained elsewhere.

## Extractable Value

1. **Let readers enter the index from its members.** A reader who recognizes one relevant document can follow it to a concept entry and then to other documents filed under that concept. This reverses the usual requirement to choose the right index heading first. [quick-win]
2. **Preserve relationships that cut across filing locations.** A tree can give a device one unambiguous home. A recorded dependency can also put it on the path from each project that uses it. For change planning, the useful question is whether someone starting at the device can trace those paths back to the affected projects. [experiment]
3. **Separate shared access from shared editing.** A gateway can expose relations already present in records. A shared wiki could additionally let the person who discovers an unrecorded dependency leave that route for the next reader. The extra benefit depends on which relations are missing and who can record them. [experiment]

## Limitations (our opinion)

Berners-Lee reports personal use and a few people browsing Enquire independently. He does not compare their success with keyword search or a maintained index, or show how often dependencies remained accurate as projects changed. His examples explain failures of a strict tree and unfamiliar keywords, not failures of every search or indexing system. The proposed read-only gateways and private annotations leave open whether contributors would maintain public links for one another. The proposal establishes neither a wiki advantage nor an agent performance gain.

## Recommended Next Action

Add a worked device-change example to [Link-following and search impose different metadata requirements](../theory/link-following-and-search-impose-different-metadata-requirements.md) that distinguishes a dependency discoverable through an existing index from one a previous investigator would have to contribute to a shared wiki.
