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

- Candidates: 3916
- exact popular domain: 2
- subdomain of popular: 3914
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2007 |
| `amazonaws.com` | 831 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 60 |
| `mi.com` | 58 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 36 |
| `amazon.com` | 34 |
| `googleapis.com` | 34 |
| `google.com` | 31 |
| `linkedin.com` | 26 |
| `akamaized.net` | 25 |
| `reddit.com` | 21 |
| `azure.com` | 17 |
| `fastly.net` | 16 |
| `spotify.com` | 14 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `dtq9oy2ckjhxu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3eyd961wi10bl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `clarity.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `stats.music.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `tapjoy-com-lb-vpc-332546193.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3vvrup2jpfiep.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1gpi088t70qaf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `springclick-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `kbox-analytics-backup.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `ads-api.x.com` | `x.com` | subdomain | hagezi_pro |
| `thrad-ad-server-alb-893608254.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dm0t14ck8pg86.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1fzw0miu1r9rc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1zrs4deyai5xm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `securemetrics.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `livetech.shopee.tw.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro |
| `d27x580xb9ao1l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `adwords.l.google.com` | `google.com` | subdomain | hagezi_pro |
| `rum19.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro |
| `dp64mxip2za0c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3t9nyds4ufoqz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `q4pjjlelmxwi.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `gqs7ohgm09537kv.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d2qmp7jjpd79k7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `voyager-telemetry-poc-prod-415691916567.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dls-udc.dqa.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `d1r08wok4169a5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `matomo-wpmudev-analytics3-898024192.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1qk9ujrmkucbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `fel-api.prod.browse.bestbuy.com` | `bestbuy.com` | subdomain | hagezi_pro |
| `d3p27nzp3rc51k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `analytics2-meride-tv.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro |
| `d16u4nxze4xw1c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `analytics-lb-543187732.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d26exkfgvy72ja.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dczhbhtz52fpi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3uj0uhi43axgb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `hosts.vggwebsitetrackingprod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `adserver-vpc-alb-3-578630024.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `nextdaymedia-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7873
- exact popular domain: 2
- subdomain of popular: 7871
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2547 |
| `amazonaws.com` | 2061 |
| `googleapis.com` | 570 |
| `xiaomi.com` | 240 |
| `azure.com` | 235 |
| `azurewebsites.net` | 195 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 102 |
| `live.com` | 99 |
| `akamaized.net` | 89 |
| `google.com` | 76 |
| `mi.com` | 72 |
| `amazon.com` | 71 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `gfk-aws-fed-prod-netquest-digital-tracker-de-eu-central-1.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `zrh20prdapp02-canary.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `d1fzw0miu1r9rc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate |
| `polaris-prod-webtag-123361413.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `7382093138-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1qk9ujrmkucbl.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `xxgame-sentry-alb-2091599632.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d1gslyvqtipqvi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, stalkerware |
| `whistleout.s3.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big |
| `1231517347-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dne6rbzy5csnc.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `6762330791-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d131nj8pwjizfu.cloudfront.net` | `cloudfront.net` | subdomain | filterslist_ko |
| `d1sjz3r2x2vk2u.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d2zafracf2u77q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `aax-us-iad.amazon.com` | `amazon.com` | subdomain | anti_ad_china, hagezi_ultimate, onehosts_xtra |
| `adserver-pub1-272492606.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d5xsfddfzb99g.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `6783194258-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `afe79c04fd8464db69f453355c110684-6aa967fe209738b1.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `d15cjcet1djbmv.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `vn-adtech-beta-infrastructure.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `forex.americanexpress.com` | `americanexpress.com` | subdomain | adrules_china, anti_ad_china |
| `edgetrksvc.g.ebay.com` | `ebay.com` | subdomain | onehosts_xtra |
| `d2s31asn9gp5vl.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `ch2prdapp01-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `aax-eu-dub.amazon.com` | `amazon.com` | subdomain | anti_ad_china, peter_lowe, steven_black |
| `nitrous-analytics.s3.amazonaws.com` | `amazonaws.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1pxzgs3x2bh98.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `dtibxkenzotu1k-xw3rs.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `sofe.ebay.com` | `ebay.com` | subdomain | hagezi_ultimate |
| `bn8prdapp02-canary.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `nnh5ze4bprgvdrmq1i1y.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `locationhistoryaggregates-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `spynet.microsoft.com` | `microsoft.com` | subdomain | onehosts_xtra |
| `phonesubmissions.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `analytics-ingestion-2000866608.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `8883141920-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `sdo6caaca3d-us-east-2.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `analytics-ttp2.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate, onehosts_xtra |

## family

- Candidates: 6089
- exact popular domain: 6
- subdomain of popular: 6083
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2785 |
| `amazonaws.com` | 1322 |
| `googleapis.com` | 499 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 144 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 71 |
| `fastly.net` | 66 |
| `mi.com` | 59 |
| `akamaized.net` | 45 |
| `google.com` | 42 |
| `amazon.com` | 41 |
| `apple.com` | 41 |
| `tiktok.com` | 41 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `hubspot.com` | 23 |
| `epicgames.com` | 17 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3vvrup2jpfiep.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2veheavfolhls.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_nsfw |
| `tunwalai-analytic-linux.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `kbox-analytics-backup.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1fzw0miu1r9rc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adamkazwire.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_doh_vpn_bypass |
| `polaris-prod-webtag-123361413.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1zrs4deyai5xm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `7382093138-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d3ivwsjpaz07p8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d1qk9ujrmkucbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `xxgame-sentry-alb-2091599632.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1gslyvqtipqvi.cloudfront.net` | `cloudfront.net` | subdomain | stalkerware |
| `d3p27nzp3rc51k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d26exkfgvy72ja.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `8732950194-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `hosts.vggwebsitetrackingprod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `adserver-vpc-alb-3-578630024.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `1231517347-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `driver-analytics-web-service.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `dhth405byn7i.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `dne6rbzy5csnc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `6762330791-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d3p8zr0ffa9t17.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2byrpuyl3x3q4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1sjz3r2x2vk2u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `tracker-load-balancer-910132794.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `sentry-infra-alb-2080716623.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `5342651654-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `adserver-pub1-272492606.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d5xsfddfzb99g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dt-external-217593033.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `6783194258-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d15cjcet1djbmv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-infrastructure.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1clmik8la8v65.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro_plus, peter_lowe |
| `d2s31asn9gp5vl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `aax-eu-dub.amazon.com` | `amazon.com` | subdomain | peter_lowe |
| `nitrous-analytics.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3310
- exact popular domain: 0
- subdomain of popular: 3310
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1990 |
| `amazonaws.com` | 624 |
| `xiaomi.com` | 96 |
| `mi.com` | 51 |
| `azurewebsites.net` | 48 |
| `samsung.com` | 40 |
| `microsoft.com` | 35 |
| `tiktok.com` | 35 |
| `apple.com` | 22 |
| `akamaized.net` | 21 |
| `newrelic.com` | 20 |
| `reddit.com` | 19 |
| `amazon.com` | 16 |
| `azure.com` | 16 |
| `google.com` | 16 |
| `fastly.net` | 15 |
| `googleapis.com` | 9 |
| `spotify.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `dtq9oy2ckjhxu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3eyd961wi10bl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `stats.music.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `tapjoy-com-lb-vpc-332546193.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3vvrup2jpfiep.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1gpi088t70qaf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `springclick-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `kbox-analytics-backup.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `ads-api.x.com` | `x.com` | subdomain | hagezi_normal |
| `thrad-ad-server-alb-893608254.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dm0t14ck8pg86.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1fzw0miu1r9rc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1zrs4deyai5xm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `livetech.shopee.tw.akamaized.net` | `akamaized.net` | subdomain | hagezi_normal |
| `d27x580xb9ao1l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dp64mxip2za0c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3t9nyds4ufoqz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2qmp7jjpd79k7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `voyager-telemetry-poc-prod-415691916567.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dls-udc.dqa.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `d1r08wok4169a5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `matomo-wpmudev-analytics3-898024192.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1qk9ujrmkucbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `fel-api.prod.browse.bestbuy.com` | `bestbuy.com` | subdomain | hagezi_normal |
| `d3p27nzp3rc51k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `analytics2-meride-tv.akamaized.net` | `akamaized.net` | subdomain | hagezi_normal |
| `d16u4nxze4xw1c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `analytics-lb-543187732.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d26exkfgvy72ja.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dczhbhtz52fpi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3uj0uhi43axgb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `hosts.vggwebsitetrackingprod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `adserver-vpc-alb-3-578630024.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `nextdaymedia-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1crt12zco2cvf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dne6rbzy5csnc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ctrwow-prod-analytics-socketserver.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `zreality-matomo-alb-613001580.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `drbccw04ifva6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2pxbld8wrqyrk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4623
- exact popular domain: 2
- subdomain of popular: 4621
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2144 |
| `amazonaws.com` | 1077 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 134 |
| `microsoft.com` | 120 |
| `live.com` | 89 |
| `azure.com` | 68 |
| `mi.com` | 59 |
| `googleapis.com` | 49 |
| `akamaized.net` | 44 |
| `tiktok.com` | 41 |
| `amazon.com` | 40 |
| `apple.com` | 39 |
| `google.com` | 39 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `hubspot.com` | 23 |
| `fastly.net` | 21 |
| `epicgames.com` | 17 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `dtq9oy2ckjhxu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3eyd961wi10bl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `clarity.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `stats.music.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `tapjoy-com-lb-vpc-332546193.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3vvrup2jpfiep.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1gpi088t70qaf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `tunwalai-analytic-linux.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `springclick-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `kbox-analytics-backup.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ads-api.x.com` | `x.com` | subdomain | hagezi_pro_plus |
| `thrad-ad-server-alb-893608254.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dm0t14ck8pg86.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1fzw0miu1r9rc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `polaris-prod-webtag-123361413.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1zrs4deyai5xm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `metrics.np.apptest.cbae.dev.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus |
| `prod-public-crm-tracking-alb-1499219140.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `securemetrics.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `livetech.shopee.tw.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `d27x580xb9ao1l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `rtb.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro_plus |
| `adwords.l.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `d12ur4xkgxd39r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `rum19.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro_plus |
| `dp64mxip2za0c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3t9nyds4ufoqz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `q4pjjlelmxwi.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `gqs7ohgm09537kv.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d2qmp7jjpd79k7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `voyager-telemetry-poc-prod-415691916567.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dls-udc.dqa.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `telemetry.connect.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1r08wok4169a5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adtech-saas-prd-chatads-assets.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `matomo-wpmudev-analytics3-898024192.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1qk9ujrmkucbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `fel-api.prod.browse.bestbuy.com` | `bestbuy.com` | subdomain | hagezi_pro_plus |
| `xxgame-sentry-alb-2091599632.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3p27nzp3rc51k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1170
- exact popular domain: 0
- subdomain of popular: 1170
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `amazonaws.com` | 489 |
| `googleapis.com` | 449 |
| `cloudfront.net` | 186 |
| `azurewebsites.net` | 17 |
| `substack.com` | 8 |
| `zendesk.com` | 6 |
| `slack.com` | 5 |
| `azure.com` | 4 |
| `tumblr.com` | 2 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `sentry.io` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d1fzw0miu1r9rc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `7382093138-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1gslyvqtipqvi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, stalkerware |
| `8732950194-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1231517347-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dhth405byn7i.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6762330791-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2zafracf2u77q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `5342651654-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6783194258-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dtibxkenzotu1k-xw3rs.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `g13g41wdtqaor0.s3.me-central-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `nnh5ze4bprgvdrmq1i1y.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `8883141920-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `86luzljunqtxp7vp.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `sdo6caaca3d-us-east-2.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `l08f38eagpdhfp.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `jon8yi28om16om5e6cr1.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `tw-account-update.s3-website-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `nd5trgc2rdcy.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `5521648284-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6423109500-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dq232sdr2.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `9452026913-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2wpc9lcvgj680.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `6312572844-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7382106622-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d26r15y2ken1t9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `1181606740-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7372144555-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3s44k86ttheoh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `exodus-wallet.global.ssl.fastly.net` | `fastly.net` | subdomain | phishing_army, phishing_filter |
| `pixzku9mls6ixqe6-brh.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `5213955725-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `newksted75f1.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `7712781144-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2nz6secq3489l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `z9ckwycnhdwj.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `edxyeua8pju9wqu2.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `8860025765-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 6214
- exact popular domain: 2
- subdomain of popular: 6212
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2354 |
| `amazonaws.com` | 1733 |
| `googleapis.com` | 554 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 173 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 68 |
| `azure.com` | 68 |
| `mi.com` | 61 |
| `akamaized.net` | 59 |
| `google.com` | 49 |
| `amazon.com` | 48 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `fastly.net` | 26 |
| `hubspot.com` | 26 |
| `reddit.com` | 26 |
| `epicgames.com` | 24 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `gfk-aws-fed-prod-netquest-digital-tracker-de-eu-central-1.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3vvrup2jpfiep.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `tunwalai-analytic-linux.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `kbox-analytics-backup.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1fzw0miu1r9rc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate |
| `polaris-prod-webtag-123361413.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1zrs4deyai5xm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `7382093138-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `events.aitour.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `d1qk9ujrmkucbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `xxgame-sentry-alb-2091599632.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1gslyvqtipqvi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, stalkerware |
| `d3p27nzp3rc51k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d26exkfgvy72ja.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `8732950194-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `hosts.vggwebsitetrackingprod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `adserver-vpc-alb-3-578630024.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `1231517347-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `driver-analytics-web-service.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `dhth405byn7i.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dne6rbzy5csnc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `6762330791-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3p8zr0ffa9t17.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2byrpuyl3x3q4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1sjz3r2x2vk2u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `tracker-load-balancer-910132794.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2zafracf2u77q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `sentry-infra-alb-2080716623.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `aax-us-iad.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `5342651654-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `adserver-pub1-272492606.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d5xsfddfzb99g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dt-external-217593033.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `6783194258-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d15cjcet1djbmv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `vn-adtech-beta-infrastructure.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1clmik8la8v65.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ads.mozilla.org` | `mozilla.org` | subdomain | hagezi_ultimate |
| `d2s31asn9gp5vl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `nitrous-analytics.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |

