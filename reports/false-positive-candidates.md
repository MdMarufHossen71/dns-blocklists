# False-positive review candidates

This report lists blocked domains that overlap with a curated list of
popular legitimate services. It is a **prioritisation aid for human
review**, not proof that a block is wrong and never an automatic
allowlist. Some entries may be intentionally blocked, and many real
false positives involve services that are not in the popular-domain
seed list at all.

If a candidate is a genuine false positive, report it with the domain,
the affected output and a short reproduction. Add a reviewed override
to `config/allowlist.txt` or a source-scoped exception in
`config/source-exceptions.yaml`.

## balanced

- Candidates: 3999
- exact popular domain: 2
- subdomain of popular: 3997
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2015 |
| `amazonaws.com` | 911 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 61 |
| `mi.com` | 58 |
| `samsung.com` | 37 |
| `apple.com` | 36 |
| `tiktok.com` | 36 |
| `amazon.com` | 35 |
| `googleapis.com` | 33 |
| `google.com` | 29 |
| `linkedin.com` | 25 |
| `reddit.com` | 21 |
| `akamaized.net` | 20 |
| `azure.com` | 16 |
| `fastly.net` | 16 |
| `spotify.com` | 15 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d1nug4fmv8zva9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dwf6crl4raal7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d14pdm1b7fi5kh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `sdk-collector-prod-723125464.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `lmj3tc24hfsp0egh.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2uu46itxfd65q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `yab-adimages.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2g8ksx1za632p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dxh2ivs16758.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `global-ad-pri-alisgp.alb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `duqamtr9ifv5t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1d38a26hlyhe3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d9yk47of1efyy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1wbjksx0xxdn3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1rkd1d0jv6skn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `gci-matomo-1676109296.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d31ph8fftb4r3x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `vodfilmy.tumblr.com` | `tumblr.com` | subdomain | hagezi_pro |
| `ffc-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `adtrack-php-loadbalancer-vpc-1246401395.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `stocks-analytics-events.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `vn-pdn-beta-us-east-1-media-metrics.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2t77mnxyo7adj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `du7wh8bicca0t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3w0arvvki19jt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d141wsrw9m4as6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d23p9gffjvre9v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d359wjs9dpy12d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2ga0x5nt7ml6e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `mob.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `telemetry.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro |
| `dqif5bl25s0bf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `adx.tv.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `staging.market.n.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `tracking.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro |
| `wap.game.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `telemetry-collector-1200739515.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2mw3lu2jj5laf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3qvcyf9oa6vhw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 8098
- exact popular domain: 2
- subdomain of popular: 8096
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2573 |
| `amazonaws.com` | 2236 |
| `googleapis.com` | 570 |
| `xiaomi.com` | 240 |
| `azure.com` | 236 |
| `azurewebsites.net` | 196 |
| `microsoft.com` | 177 |
| `windows.com` | 120 |
| `apple.com` | 101 |
| `live.com` | 101 |
| `akamaized.net` | 83 |
| `google.com` | 75 |
| `amazon.com` | 73 |
| `mi.com` | 72 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `tiktok.com` | 52 |
| `facebook.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `legal.x.com` | `x.com` | subdomain | hagezi_ultimate |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate |
| `yab-adimages.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, peter_lowe, steven_black |
| `global-ad-pri-alisgp.alb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `business-monitor-production.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `momo-jp-ecdmp-track-lb-1244729043.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1d38a26hlyhe3.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d9yk47of1efyy.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `vodfilmy.tumblr.com` | `tumblr.com` | subdomain | hagezi_ultimate, oisd_big, steven_black |
| `stocks-analytics-events.apple.com` | `apple.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, hagezi_ultimate, onehosts_xtra, steven_black |
| `bokamalas.s3.eu-west-3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `mob.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `par02p.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `telemetry.mozilla.org` | `mozilla.org` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `tracking.epicgames.com` | `epicgames.com` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, onehosts_xtra, peter_lowe, steven_black |
| `8133838479-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `a.www.walmart.com` | `walmart.com` | subdomain | hagezi_ultimate |
| `d2q52i8yx3j68p.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `ads-server-lb-2025-347698553.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `bot-detection-function-app.azurewebsites.net` | `azurewebsites.net` | subdomain | onehosts_xtra |
| `bb2aiu-kjhvf-hkhgf.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `migcreport.g.mi.com` | `mi.com` | subdomain | adrules_china, anti_ad_china |
| `par23prdapp02-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `aan.amazon.com` | `amazon.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra, steven_black, turkish_ad_hosts |
| `d15kuuu3jqrln7.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `sn7prdapp01-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `workweek-ads-production.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d4q1chv3fm4t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `insight.business.hsbc.com` | `hsbc.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra |
| `moltron-pa.clients6.google.com` | `google.com` | subdomain | onehosts_xtra |
| `d24502rd02eo9t.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `ads-1202260457.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `f8.market.xiaomi.com` | `xiaomi.com` | subdomain | onehosts_xtra |
| `searchlabspartnerservice-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `dsm06prdapp02-canary.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `d3tozt7si7bmf7.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d3pvcolmug0tz6.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `metrics.citibank.com` | `citibank.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, onehosts_xtra |
| `vine-reserve-club-bakup-prod.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `analytics-santander-co-uk-378667789.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |

## family

- Candidates: 6236
- exact popular domain: 6
- subdomain of popular: 6230
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2806 |
| `amazonaws.com` | 1413 |
| `googleapis.com` | 498 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 145 |
| `microsoft.com` | 121 |
| `live.com` | 92 |
| `azure.com` | 71 |
| `fastly.net` | 66 |
| `mi.com` | 58 |
| `tiktok.com` | 44 |
| `amazon.com` | 43 |
| `apple.com` | 40 |
| `google.com` | 40 |
| `samsung.com` | 38 |
| `akamaized.net` | 36 |
| `linkedin.com` | 35 |
| `hubspot.com` | 29 |
| `reddit.com` | 26 |
| `epicgames.com` | 21 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `dwf6crl4raal7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `legal.x.com` | `x.com` | subdomain | hagezi_pro_plus |
| `sdk-collector-prod-723125464.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dq8px0bb4u50o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `yab-adimages.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus, peter_lowe |
| `global-ad-pri-alisgp.alb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `5311720466-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d2y1e44ua82vlq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_nsfw |
| `d1d38a26hlyhe3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d9yk47of1efyy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vodfilmy.tumblr.com` | `tumblr.com` | subdomain | hagezi_pro_plus |
| `stocks-analytics-events.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `bokamalas.s3.eu-west-3.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `mob.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `telemetry.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro_plus |
| `tracking.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus, peter_lowe |
| `8133838479-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `edxyeua8pju9wqu2.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `a.www.walmart.com` | `walmart.com` | subdomain | hagezi_pro_plus |
| `d2q52i8yx3j68p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads-server-lb-2025-347698553.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `tracking-api-prod-alb-1867888358.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `6151968234-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d2x0u7rtw4p89p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `aan.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `d15kuuu3jqrln7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d92yxtoxcq7j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_nsfw |
| `insight.business.hsbc.com` | `hsbc.com` | subdomain | hagezi_pro_plus |
| `d29jaiwnwv8nkg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d24502rd02eo9t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads-1202260457.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3diycnsy23cmx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `searchlabspartnerservice-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d3u1yxdryk60a0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `twitter-badges.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `clarity-ingest-eus-e-sc.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `d3tozt7si7bmf7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3pvcolmug0tz6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `analytics-santander-co-uk-378667789.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3408
- exact popular domain: 0
- subdomain of popular: 3408
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1990 |
| `amazonaws.com` | 649 |
| `xiaomi.com` | 157 |
| `mi.com` | 54 |
| `azurewebsites.net` | 50 |
| `microsoft.com` | 48 |
| `samsung.com` | 40 |
| `tiktok.com` | 35 |
| `apple.com` | 21 |
| `newrelic.com` | 20 |
| `reddit.com` | 19 |
| `amazon.com` | 18 |
| `akamaized.net` | 16 |
| `fastly.net` | 16 |
| `google.com` | 16 |
| `azure.com` | 14 |
| `spotify.com` | 10 |
| `ebay.com` | 8 |
| `googleapis.com` | 8 |
| `hubspot.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d1nug4fmv8zva9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dwf6crl4raal7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d14pdm1b7fi5kh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `sdk-collector-prod-723125464.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2uu46itxfd65q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `yab-adimages.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2g8ksx1za632p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dxh2ivs16758.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `global-ad-pri-alisgp.alb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `duqamtr9ifv5t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1d38a26hlyhe3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d9yk47of1efyy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1wbjksx0xxdn3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1rkd1d0jv6skn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `gci-matomo-1676109296.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d31ph8fftb4r3x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vodfilmy.tumblr.com` | `tumblr.com` | subdomain | hagezi_normal |
| `stocks-analytics-events.apple.com` | `apple.com` | subdomain | hagezi_normal |
| `vn-pdn-beta-us-east-1-media-metrics.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2t77mnxyo7adj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `du7wh8bicca0t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3w0arvvki19jt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d141wsrw9m4as6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d23p9gffjvre9v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d359wjs9dpy12d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2ga0x5nt7ml6e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mob.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `telemetry.mozilla.org` | `mozilla.org` | subdomain | hagezi_normal |
| `dqif5bl25s0bf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `adx.tv.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `staging.market.n.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `wap.game.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `telemetry-collector-1200739515.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2mw3lu2jj5laf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3qvcyf9oa6vhw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-adtech-beta-us-east-1-backend-creative.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1ev866ubw90c6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `tracker-load-balancer-matomo-1106885468.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `archer.westeurope.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_normal |

## pro

- Candidates: 4766
- exact popular domain: 2
- subdomain of popular: 4764
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2165 |
| `amazonaws.com` | 1163 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 135 |
| `microsoft.com` | 120 |
| `live.com` | 92 |
| `azure.com` | 68 |
| `mi.com` | 58 |
| `googleapis.com` | 48 |
| `tiktok.com` | 44 |
| `amazon.com` | 42 |
| `apple.com` | 38 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `akamaized.net` | 35 |
| `linkedin.com` | 35 |
| `hubspot.com` | 29 |
| `reddit.com` | 25 |
| `epicgames.com` | 21 |
| `fastly.net` | 21 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d1nug4fmv8zva9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dwf6crl4raal7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `legal.x.com` | `x.com` | subdomain | hagezi_pro_plus |
| `sdk-collector-prod-723125464.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `lmj3tc24hfsp0egh.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `yab-adimages.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dxh2ivs16758.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `global-ad-pri-alisgp.alb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `duqamtr9ifv5t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1d38a26hlyhe3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d9yk47of1efyy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1rkd1d0jv6skn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `gci-matomo-1676109296.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `vodfilmy.tumblr.com` | `tumblr.com` | subdomain | hagezi_pro_plus |
| `ffc-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `adtrack-php-loadbalancer-vpc-1246401395.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `stocks-analytics-events.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `vn-pdn-beta-us-east-1-media-metrics.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d141wsrw9m4as6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ssgtm-fazer-tagging-server.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d359wjs9dpy12d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `mob.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `telemetry.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro_plus |
| `dqif5bl25s0bf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `staging.market.n.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `tracking.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus |
| `telemetry-collector-1200739515.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dualstack.tracker-alb-554943623.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3qvcyf9oa6vhw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1ev866ubw90c6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `edxyeua8pju9wqu2.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `archer.westeurope.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `a.www.walmart.com` | `walmart.com` | subdomain | hagezi_pro_plus |
| `d2q52i8yx3j68p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads-server-lb-2025-347698553.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `tracking-api-prod-alb-1867888358.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2x0u7rtw4p89p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dkus30wj6f84p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `aan.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1342
- exact popular domain: 0
- subdomain of popular: 1342
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `amazonaws.com` | 650 |
| `googleapis.com` | 449 |
| `cloudfront.net` | 199 |
| `azurewebsites.net` | 16 |
| `substack.com` | 8 |
| `zendesk.com` | 6 |
| `slack.com` | 5 |
| `azure.com` | 4 |
| `tumblr.com` | 2 |
| `gstatic.com` | 1 |
| `monday.com` | 1 |
| `sentry.io` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `5311720466-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `bokamalas.s3.eu-west-3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `8133838479-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `edxyeua8pju9wqu2.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `6151968234-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `bb2aiu-kjhvf-hkhgf.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d4q1chv3fm4t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `vine-reserve-club-bakup-prod.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `8822103575-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6762262463-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dzcx04lyk9hjp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `2ze92.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2oc8r72icrxft.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `38jj9nkog6cue.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `vtuz9en6rlqa.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d2jj9femgw05xz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d128xibclnq36p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `6381671012-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5419d6ec-ab7a-4da0-b957-71afb445a1bd.s3.ap-northeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `9h2uawhvxkk0pc.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `q2thwmniiab-xsc4mrav.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `5512442560-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1133125267-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `lksjdhg0-sksjf-pskxdhfc1.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `a637ctvve4la.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `1231069676-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `eboksx.s3.eu-west-3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `telcomprodicci.slack.com` | `slack.com` | subdomain | hagezi_tif |
| `5251478807-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `breloadingmrank-58ey9h.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `vry1c9qmofnkp1uraf7d.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6581959769-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8732970877-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `g6fej22mfwcumraf.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `8451899018-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8862768766-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `mexico-cashpay-test.s3.dualstack.mx-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `alb-bumpyard-webservers-1450783685.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `previewdocs061026000sharedcscloud.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7681774863-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 6419
- exact popular domain: 2
- subdomain of popular: 6417
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2381 |
| `amazonaws.com` | 1890 |
| `googleapis.com` | 554 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 171 |
| `live.com` | 95 |
| `microsoft.com` | 95 |
| `azure.com` | 69 |
| `apple.com` | 67 |
| `mi.com` | 61 |
| `akamaized.net` | 52 |
| `amazon.com` | 50 |
| `google.com` | 48 |
| `linkedin.com` | 48 |
| `tiktok.com` | 47 |
| `samsung.com` | 37 |
| `hubspot.com` | 31 |
| `reddit.com` | 26 |
| `fastly.net` | 25 |
| `epicgames.com` | 24 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `legal.x.com` | `x.com` | subdomain | hagezi_ultimate |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `yab-adimages.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `global-ad-pri-alisgp.alb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `business-monitor-production.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `momo-jp-ecdmp-track-lb-1244729043.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1d38a26hlyhe3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d9yk47of1efyy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `vodfilmy.tumblr.com` | `tumblr.com` | subdomain | hagezi_ultimate |
| `stocks-analytics-events.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `bokamalas.s3.eu-west-3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `mob.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `telemetry.mozilla.org` | `mozilla.org` | subdomain | hagezi_ultimate |
| `tracking.epicgames.com` | `epicgames.com` | subdomain | hagezi_ultimate |
| `8133838479-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `a.www.walmart.com` | `walmart.com` | subdomain | hagezi_ultimate |
| `d2q52i8yx3j68p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ads-server-lb-2025-347698553.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `bb2aiu-kjhvf-hkhgf.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `aan.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `d15kuuu3jqrln7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `workweek-ads-production.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d4q1chv3fm4t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `insight.business.hsbc.com` | `hsbc.com` | subdomain | hagezi_ultimate |
| `d24502rd02eo9t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ads-1202260457.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `searchlabspartnerservice-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d3tozt7si7bmf7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3pvcolmug0tz6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `vine-reserve-club-bakup-prod.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `analytics-santander-co-uk-378667789.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `8822103575-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `clickbank-apache-54377296.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1vl8wytztdz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2z0twhaibasxg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `track.hubspot.com` | `hubspot.com` | subdomain | hagezi_ultimate |
| `6762262463-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `report-uri.cloudflare.com` | `cloudflare.com` | subdomain | hagezi_ultimate |
| `ads-img.mozilla.org` | `mozilla.org` | subdomain | hagezi_ultimate |
| `113vod-adaptive.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |

