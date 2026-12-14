# Awesome Incident Response [![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome) [![Check URLs](https://github.com/YOUR_USERNAME/awesome-incident-response/actions/workflows/check_urls.yml/badge.svg)](https://github.com/YOUR_USERNAME/awesome-incident-response/actions/workflows/check_urls.yml)

> A curated list of tools and resources for security incident response, to help security analysts and DFIR teams.

Digital Forensics and Incident Response (DFIR) teams manage the response to a security incident: they gather evidence, remediate the damage, and put controls in place so it does not happen again.

New to this repo? Read [docs/HOW-IT-WORKS.md](docs/HOW-IT-WORKS.md).

## Contents

- [Adversary Emulation](#adversary-emulation)
- [All-In-One Tools](#all-in-one-tools)
- [Communities](#communities)
- [Disk Image Creation Tools](#disk-image-creation-tools)
- [Evidence Collection](#evidence-collection)
- [Incident Management](#incident-management)
- [Knowledge Bases](#knowledge-bases)
- [Linux Distributions](#linux-distributions)
- [Log Analysis Tools](#log-analysis-tools)
- [Memory Analysis Tools](#memory-analysis-tools)
- [Memory Imaging Tools](#memory-imaging-tools)
- [Other Lists](#other-lists)
- [Playbooks](#playbooks)
- [Process Dump Tools](#process-dump-tools)
- [Sandboxing/Reversing Tools](#sandboxingreversing-tools)
- [Scanner Tools](#scanner-tools)
- [Timeline Tools](#timeline-tools)
- [Windows Evidence Collection](#windows-evidence-collection)

## IR Tools Collection

### Adversary Emulation

* [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) - Small, portable detection tests mapped to MITRE ATT&CK.
* [Caldera](https://github.com/mitre/caldera) - Automated adversary emulation platform from MITRE.

### All-In-One Tools

* [Autopsy](https://github.com/sleuthkit/autopsy) - GUI digital forensics platform built on The Sleuth Kit.
* [GRR Rapid Response](https://github.com/google/grr) - Remote live forensics framework for scalable investigation and triage.
* [Velociraptor](https://github.com/Velocidex/velociraptor) - Endpoint visibility and collection tool driven by a query language (VQL).

### Communities

* [FIRST](https://www.first.org/) - Forum of Incident Response and Security Teams, a global community of CSIRTs.

### Disk Image Creation Tools

* [dc3dd](https://sourceforge.net/projects/dc3dd/) - Patched version of GNU dd with forensic features such as hashing and error logging.
* [dcfldd](https://github.com/resurrecting-open-source-projects/dcfldd) - Enhanced dd for forensics with on-the-fly hashing and split output.

### Evidence Collection

* [CyLR](https://github.com/orlikoski/CyLR) - Fast collector of forensic artifacts from live Windows, Linux and macOS systems.
* [Kansa](https://github.com/davehull/Kansa) - PowerShell framework for incident response data collection at scale.

### Incident Management

* [Cortex](https://github.com/TheHive-Project/Cortex) - Observable analysis and active response engine that works with TheHive.
* [FIR](https://github.com/certsocietegenerale/FIR) - Fast Incident Response, a cybersecurity incident management platform.
* [TheHive](https://github.com/TheHive-Project/TheHive) - Scalable security incident response platform for SOCs and CERTs.

### Knowledge Bases

* [MITRE ATT&CK](https://attack.mitre.org/) - Knowledge base of adversary tactics and techniques based on real-world observations.

### Linux Distributions

* [CAINE](https://www.caine-live.net/) - Computer Aided Investigative Environment, a forensics-focused live distribution.
* [SIFT Workstation](https://www.sans.org/tools/sift-workstation/) - SANS Ubuntu-based toolkit for forensic analysis and incident response.

### Log Analysis Tools

* [Chainsaw](https://github.com/WithSecureLabs/chainsaw) - Rapidly search and hunt through Windows event logs.
* [Hayabusa](https://github.com/Yamato-Security/hayabusa) - Sigma-based threat hunting and timeline generator for Windows event logs.
* [Sigma](https://github.com/SigmaHQ/sigma) - Generic, vendor-neutral signature format for log events.

### Memory Analysis Tools

* [Volatility 3](https://github.com/volatilityfoundation/volatility3) - Open source framework for extracting digital artifacts from memory dumps.

### Memory Imaging Tools

* [LiME](https://github.com/504ensicsLabs/LiME) - Loadable kernel module that acquires memory from Linux and Android devices.
* [WinPmem](https://github.com/Velocidex/WinPmem) - Windows physical memory acquisition tool.

### Other Lists

* [awesome-forensics](https://github.com/cugu/awesome-forensics) - Curated list of free forensic analysis tools and resources.
* [awesome-incident-response (original)](https://github.com/meirwah/awesome-incident-response) - The list this repository is modelled on.

### Playbooks

* [IRM](https://github.com/certsocietegenerale/IRM) - Incident Response Methodologies from CERT Societe Generale, one-page guides per incident type.

### Process Dump Tools

* [ProcDump](https://learn.microsoft.com/en-us/sysinternals/downloads/procdump) - Sysinternals utility that writes process memory dumps, including on triggers.

### Sandboxing/Reversing Tools

* [CAPE Sandbox](https://github.com/kevoreilly/CAPEv2) - Malware sandbox that extracts payloads and configuration from malware.

### Scanner Tools

* [Loki](https://github.com/Neo23x0/Loki) - Simple IOC and YARA scanner for compromise assessment.
* [YARA](https://github.com/VirusTotal/yara) - Pattern matching tool for identifying and classifying malware.

### Timeline Tools

* [Plaso](https://github.com/log2timeline/plaso) - Python engine behind log2timeline that builds super timelines from many sources.
* [Timesketch](https://github.com/google/timesketch) - Collaborative forensic timeline analysis.

### Windows Evidence Collection

* [Sysinternals Suite](https://learn.microsoft.com/en-us/sysinternals/downloads/sysinternals-suite) - Microsoft's collection of troubleshooting and investigation utilities.

## License

[Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for credit to the original project.
