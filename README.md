# Cloudflare Edge IP Monitor

An automated Python network security utility designed to monitor changes in Cloudflare's public IPv4 allocation space. This script serves as an operational heartbeat and security compliance tool, tracking upstream edge infrastructure shifts and alerting network administrators via email.

## Use Case & Architecture

When protecting web infrastructure behind Cloudflare, standard industry best practice dictates restricting traffic at the local perimeter firewall or Access Control List (ACL) level to only allow packets originating from Cloudflare's public IP subnets. 

Because Cloudflare occasionally updates or registers new network blocks, administrators risk configuration drift, leading to either accidental service lockouts or packet drops. This tool automates the validation process, ensuring your perimeter rules stay safely aligned with modern infrastructure modifications.

## Technical Features

- **Stateful Caching:** Automatically persists current IP allocations locally to optimize network traffic and prevent redundant alerts.
- **Unified Diff Alerts:** Generates a cryptographic-style unified line delta, identifying exactly which network ranges were added (`+`) or removed (`-`).
- **Fail-Safe Exception Handling:** Built with error boundaries and connection timeouts to handle transient network outages or DNS failures gracefully.
