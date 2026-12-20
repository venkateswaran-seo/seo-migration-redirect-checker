# SEO Migration Redirect Checker

Python tool and checklist system to protect organic traffic during website migration by validating 301 redirects, redirect chains, and final URL intent match.

## Problem
Website migration can cause ranking and traffic loss if old URLs redirect to wrong pages, homepage, or through redirect chains. Manual checking hundreds of URLs is slow and error prone.

## What This Project Includes
- URL mapping template with GSC clicks, impressions, backlinks, and priority
- Migration checklist: Pre-migration, Staging, Launch, Post Day 7/14/28
- Python redirect checker to validate status code, hops, and final URL

## Migration Rules Followed
- One old URL redirects to one closest relevant new URL
- 301 permanent redirect for migration
- No redirect chain, old URL directly to final URL
- No redirect all pages to homepage, intent mismatch causes soft 404
- Baseline recording before migration and monitoring after launch

## How to Use
1. Prepare mapping CSV with old_url and new_url columns
2. Run: python redirect_checker.py sample_mapping.csv
3. Review output for Chain, Wrong Final URL, or OK status
4. Fix high priority money pages first

## Skills Demonstrated
Technical SEO, Website Migration, Redirect Mapping, Python Automation, Search Console Data Analysis, Post-Migration Monitoring
