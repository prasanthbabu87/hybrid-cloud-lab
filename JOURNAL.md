# Learning journal

A plain-English log, newest first. A new entry is added each Friday.

## Friday 25 December 2026: three lists become one

**What was built.** [hybrid-asset-inventory](https://github.com/prasanthbabu87/hybrid-asset-inventory) can now read server lists from AWS and Azure as well as the company's own data centre. One command prints all 17 made-up sample servers in a single register, says how many came from each place, and names the 5 that have no owner.

**The idea to remember.** A total is only useful if you know what it covers. One AWS file covers one account and one region, so a tidy report can still miss servers in a region nobody exported. The tool refuses an AWS file marked as unfinished, but a person still has to ask whether every account, region and Azure subscription was included.

**A small decision worth explaining.** AWS keeps listing deleted servers for a short while. The tool leaves them out of the total but names them. An auditor can then see why the count differs from the original file.

**Next.** Compare the register with a list of approved servers, to find ones nobody signed off.

## Tuesday 22 December 2026: getting started

**What was built.** This home page, and the first piece of [hybrid-asset-inventory](https://github.com/prasanthbabu87/hybrid-asset-inventory). It reads a data centre's server list and reports which servers have no owner or no stated purpose.

**The idea to remember.** The tool stops when it finds a row it cannot trust instead of skipping it. Skipping would leave the list one server short without anyone knowing. Auditors call this concern *completeness*.

**Next.** Teach the tool to read an AWS server list.
