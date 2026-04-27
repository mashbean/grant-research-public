# Publication Safety Checklist

Use this checklist before making any grant research repository public.

## Remove

- personal names, email addresses, phone numbers, addresses, IDs, and account handles
- legal entity records, tax details, banking details, contracts, invoices, and signatures
- unreleased budgets, salaries, rates, and internal cost assumptions
- private user metrics, revenue numbers, activity data, and community statistics
- internal strategy, funder prioritization, reviewer feedback, and application status
- media files, transcripts, pitch decks, raw source archives, and shared-drive links
- partner, client, donor, or funder names that were not approved for public mention
- symlinks that point to private local folders or shared drives

## Rewrite

- applicant names as `[Applicant]`
- project names as `[Project]`
- partner names as `[Partner]`
- funder names as `[Funder]` unless already approved for a public example
- budget amounts as ranges or placeholders
- dates as generic schedule references unless exact dates are public and still current
- private lessons as reusable methods

## Verify

- `rg -n -i "email|phone|address|passport|tax|bank|salary|contract|invoice|signature" .`
- `find . -type l -ls`
- `git ls-files`
- `git ls-files --others --exclude-standard`
- `git status --short`

## Publish

Only publish files that pass all of these checks:

- no private names
- no personal data
- no private source content
- no hidden symlink to private storage
- no live application strategy
- no unverified claim presented as fact
