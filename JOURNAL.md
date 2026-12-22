# Learning journal

A plain-English log, newest first. A new entry is added each Friday.

## Tuesday 22 December 2026: getting started

**What was built.** This home page, and the first piece of [hybrid-asset-inventory](https://github.com/prasanthbabu87/hybrid-asset-inventory). It reads a data centre's server list and reports which servers have no owner or no stated purpose.

**The idea to remember.** The tool stops when it finds a row it cannot trust instead of skipping it. Skipping would leave the list one server short without anyone knowing. Auditors call this concern *completeness*.

**Next.** Teach the tool to read an AWS server list.
