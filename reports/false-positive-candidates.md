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

- Candidates: 3789
- exact popular domain: 2
- subdomain of popular: 3787
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2000 |
| `amazonaws.com` | 719 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 62 |
| `mi.com` | 57 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 37 |
| `googleapis.com` | 35 |
| `amazon.com` | 34 |
| `google.com` | 29 |
| `linkedin.com` | 25 |
| `akamaized.net` | 24 |
| `reddit.com` | 21 |
| `azure.com` | 18 |
| `fastly.net` | 15 |
| `spotify.com` | 13 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `tags.spotify.com` | `spotify.com` | subdomain | hagezi_pro |
| `d1ugiptma3cglb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ogads-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `d12czbu0tltgqq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `bundleadmin.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_filter |
| `analyticsinsights-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `d39yds8oe4n4jq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `instaread-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `server-54-230-216-203.mrs50.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2nzjxafm0iowq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `server-13-225-78-98.fra2.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `crashlyticsreports-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `d2kd9y1bp4zc6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ads-frontier.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro |
| `cardapio-api-analytics-prd-alb-19443409.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3hs51abvkuanv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d28xpw6kh69p7p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `rnymohjs.telemetry.connect.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1dcnte8mfzkpv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `prod-databridge-external-alb-1023055160.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `mm-miuilog.sms.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `mx-miuilog.sms.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d1wv5x2u0qrvjw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1b0fk9ns6n0w9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1aa9f6zukqylf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `arclight.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro |
| `tj1.stagingouter.pay.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `ddvfoj5yrl2oi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d20903hof2l33q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dlh8c15zw7vfn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d33nui33dvl0el.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `detwzgl8cvciv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `media.pre.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `countly-pf-alb-1209451045.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `register.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d13qwbj37sfx89.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2k8yz7zlc0yyi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3f5pyioow99x0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `stats-fm.music.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `sst.wise.com` | `wise.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7630
- exact popular domain: 2
- subdomain of popular: 7628
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2528 |
| `amazonaws.com` | 1865 |
| `googleapis.com` | 571 |
| `xiaomi.com` | 240 |
| `azure.com` | 233 |
| `azurewebsites.net` | 187 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 100 |
| `live.com` | 99 |
| `akamaized.net` | 89 |
| `google.com` | 76 |
| `amazon.com` | 71 |
| `mi.com` | 71 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `diagassets.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `ogads-pa.googleapis.com` | `googleapis.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra, peter_lowe, steven_black |
| `analyticsinsights-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `cf.iadsdk.apple.com` | `apple.com` | subdomain | abpvn, steven_black |
| `1133053674-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `tj1.stagingouter.pay.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `driver-analytics-web-service.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `8820010728-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dcqtn1np2a3xz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `vn-adtech-beta-us-east-1-content-metadata.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `6881221536-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `adstvb.akamaized.net` | `akamaized.net` | subdomain | onehosts_xtra |
| `metrics.us-vaametp1.e60.prod.infra.webex.com` | `webex.com` | subdomain | hagezi_ultimate |
| `d3q4tlm7pw29zr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate |
| `d1f5e6p0r74ryd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `dp-rsm-prod.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `global-check-itbusiness.azurewebsites.net` | `azurewebsites.net` | subdomain | oisd_big, onehosts_xtra |
| `dlmr7hpb2buud.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d3eksfxlf7bv9h.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `apahflfit2015.samsung.com` | `samsung.com` | subdomain | onehosts_xtra |
| `news-abroad.vivo.com` | `vivo.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `adn-tktracking-virginia-621472495.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | steven_black |
| `analyticshub.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `dfck9uqiatqhh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big |
| `amzn-sidewalk-gw-logs-us-east-1-prod.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2fnnovf9qvlf2.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d6deij4k3ikap.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `ads.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `stack8-collector-1085492970.ap-southeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dr8pk6ovub897.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate |
| `srv-app-tracking02-alb-v2-4769044.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2yc6hxtq0phup.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `dokl7xqu9svnv.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `match-visualsearch.amazon.com` | `amazon.com` | subdomain | onehosts_xtra |
| `d31y97ze264gaa.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra |
| `7931591024-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1v7zp4iefx112.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `informer-cdn.monday.com` | `monday.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d2vwsmst56j4zq.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `pages.atlassian.com` | `atlassian.com` | subdomain | hagezi_ultimate, onehosts_xtra |

## family

- Candidates: 5875
- exact popular domain: 6
- subdomain of popular: 5869
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2729 |
| `amazonaws.com` | 1201 |
| `googleapis.com` | 499 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 139 |
| `microsoft.com` | 122 |
| `live.com` | 89 |
| `azure.com` | 69 |
| `fastly.net` | 65 |
| `mi.com` | 58 |
| `akamaized.net` | 45 |
| `tiktok.com` | 42 |
| `amazon.com` | 41 |
| `apple.com` | 41 |
| `google.com` | 40 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `hubspot.com` | 18 |
| `epicgames.com` | 17 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `ogads-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus, peter_lowe |
| `heineken-tagging-server-fug9c5fmdfbfdjbv.westeurope-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `analyticsinsights-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `ads-frontier.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `1133053674-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d1b0fk9ns6n0w9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1aa9f6zukqylf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `arclight.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro_plus |
| `tj1.stagingouter.pay.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d20903hof2l33q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d33nui33dvl0el.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `driver-analytics-web-service.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `s0-9-002-1.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `8820010728-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `cirrus-full-snapshots-track-csv-v1-0-na-prod.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dcqtn1np2a3xz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-us-east-1-content-metadata.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `5512572357-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d15zz1wnshx5hy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `6881221536-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d36zfztxfflmqo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `metrics.us-vaametp1.e60.prod.infra.webex.com` | `webex.com` | subdomain | hagezi_pro_plus |
| `d1su7676ffyt2e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3q4tlm7pw29zr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `id.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `d3a56eqmhwvppz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `f.freetls.fastly.net` | `fastly.net` | subdomain | hagezi_doh_vpn_bypass |
| `d8a69dni6x2i5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `clarity-ingest-eus-sc.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `dlmr7hpb2buud.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3eksfxlf7bv9h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `news-abroad.vivo.com` | `vivo.com` | subdomain | hagezi_pro_plus |
| `newsamericans89.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |
| `m4vt1m0f1f28jiwwlk6u.s3.eu-south-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `8942736627-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `analyticshub.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `6761717329-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `beans.opensuse.org` | `opensuse.org` | subdomain | hagezi_pro_plus |
| `ddixfspl.s3.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `dfck9uqiatqhh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3208
- exact popular domain: 0
- subdomain of popular: 3208
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1983 |
| `amazonaws.com` | 584 |
| `xiaomi.com` | 70 |
| `azurewebsites.net` | 48 |
| `mi.com` | 46 |
| `samsung.com` | 40 |
| `tiktok.com` | 36 |
| `microsoft.com` | 35 |
| `apple.com` | 20 |
| `newrelic.com` | 20 |
| `akamaized.net` | 19 |
| `reddit.com` | 19 |
| `amazon.com` | 16 |
| `azure.com` | 15 |
| `fastly.net` | 14 |
| `google.com` | 14 |
| `googleapis.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |
| `substack.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `tags.spotify.com` | `spotify.com` | subdomain | hagezi_normal |
| `d1ugiptma3cglb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ogads-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_normal |
| `d12czbu0tltgqq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d39yds8oe4n4jq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `instaread-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `server-54-230-216-203.mrs50.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2nzjxafm0iowq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2kd9y1bp4zc6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads-frontier.tiktok.com` | `tiktok.com` | subdomain | hagezi_normal |
| `cardapio-api-analytics-prd-alb-19443409.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3hs51abvkuanv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d28xpw6kh69p7p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1dcnte8mfzkpv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `prod-databridge-external-alb-1023055160.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1wv5x2u0qrvjw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1b0fk9ns6n0w9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1aa9f6zukqylf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `arclight.vimeo.com` | `vimeo.com` | subdomain | hagezi_normal |
| `ddvfoj5yrl2oi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d20903hof2l33q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dlh8c15zw7vfn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d33nui33dvl0el.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `detwzgl8cvciv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `countly-pf-alb-1209451045.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d13qwbj37sfx89.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2k8yz7zlc0yyi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3f5pyioow99x0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `stats-fm.music.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `sst.wise.com` | `wise.com` | subdomain | hagezi_normal |
| `dwebwj8qthne8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3ea0dyj1ehgcr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `w39-reporting-csp.reddit.com` | `reddit.com` | subdomain | hagezi_normal |
| `metrics-live-1718200077.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `cirrus-full-snapshots-track-csv-v1-0-na-prod.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `helium-mobile-prod-metrics.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dcqtn1np2a3xz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1esebcdm6wx7j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-adtech-beta-us-east-1-content-metadata.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2qhg50jab93jy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4433
- exact popular domain: 2
- subdomain of popular: 4431
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2115 |
| `amazonaws.com` | 952 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 130 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 66 |
| `mi.com` | 58 |
| `googleapis.com` | 49 |
| `akamaized.net` | 44 |
| `tiktok.com` | 42 |
| `amazon.com` | 40 |
| `apple.com` | 39 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 24 |
| `fastly.net` | 20 |
| `hubspot.com` | 18 |
| `epicgames.com` | 17 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `tags.spotify.com` | `spotify.com` | subdomain | hagezi_pro_plus |
| `d1ugiptma3cglb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ogads-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `heineken-tagging-server-fug9c5fmdfbfdjbv.westeurope-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d12czbu0tltgqq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `bundleadmin.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_filter |
| `analyticsinsights-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d39yds8oe4n4jq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `instaread-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `server-54-230-216-203.mrs50.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2nzjxafm0iowq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `server-13-225-78-98.fra2.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `crashlyticsreports-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d2kd9y1bp4zc6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads2-asp-404559882.ap-northeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ads-frontier.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `cardapio-api-analytics-prd-alb-19443409.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3hs51abvkuanv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d28xpw6kh69p7p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1dcnte8mfzkpv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `prod-databridge-external-alb-1023055160.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `mm-miuilog.sms.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `mx-miuilog.sms.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d1wv5x2u0qrvjw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1b0fk9ns6n0w9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1aa9f6zukqylf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `arclight.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro_plus |
| `tj1.stagingouter.pay.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `ddvfoj5yrl2oi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d20903hof2l33q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `app.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `dlh8c15zw7vfn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d33nui33dvl0el.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `detwzgl8cvciv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `prod-adservices-prod-alb-lb-213069934.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `media.pre.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `driver-analytics-web-service.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `countly-pf-alb-1209451045.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `graph-fallback.instagram.com` | `instagram.com` | subdomain | hagezi_pro_plus |
| `register.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1080
- exact popular domain: 0
- subdomain of popular: 1080
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `googleapis.com` | 450 |
| `amazonaws.com` | 402 |
| `cloudfront.net` | 182 |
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
| `1133053674-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `s0-9-002-1.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `8820010728-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5512572357-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6881221536-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3q4tlm7pw29zr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `newsamericans89.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |
| `m4vt1m0f1f28jiwwlk6u.s3.eu-south-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `8942736627-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6761717329-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ddixfspl.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `public-resource-1762446289237946500.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7931591024-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1v7zp4iefx112.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1xx2v8vyqtw3p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `6751745471-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `public-redirect-1774581129390500600.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dzs55b7slwyx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `8862768766-miejsca.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3g4zswpacwtfb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, stalkerware |
| `amzn-aurbvviojo.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d373n2hi69hqg3.cloudfront.net` | `cloudfront.net` | subdomain | dandelion_antimalware, hagezi_tif |
| `5922058654-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1fcoizt7mje85.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `telcomprodicci.slack.com` | `slack.com` | subdomain | hagezi_tif |
| `dzbkl37t8az8q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `8992214210-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1251455968-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9591288663-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5251478807-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `spc-runtimes.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, stalkerware |
| `8621597056-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `abode-dashboard-media.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `dv25cfe4fmu5k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `8792504937-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6020129533-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5321141965-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `cryp8.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `e22uab72m2qbbp93zy6x.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `usps-vmts.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army |

## ultimate

- Candidates: 5941
- exact popular domain: 2
- subdomain of popular: 5939
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2324 |
| `amazonaws.com` | 1522 |
| `googleapis.com` | 555 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 165 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 66 |
| `azure.com` | 66 |
| `mi.com` | 60 |
| `akamaized.net` | 58 |
| `amazon.com` | 48 |
| `google.com` | 48 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `hubspot.com` | 26 |
| `fastly.net` | 25 |
| `reddit.com` | 25 |
| `facebook.com` | 21 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `diagassets.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `ogads-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `heineken-tagging-server-fug9c5fmdfbfdjbv.westeurope-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `analyticsinsights-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `ads-frontier.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate |
| `d2dvy74lyjayxz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `1133053674-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1b0fk9ns6n0w9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1aa9f6zukqylf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `arclight.vimeo.com` | `vimeo.com` | subdomain | hagezi_ultimate |
| `tj1.stagingouter.pay.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d20903hof2l33q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d33nui33dvl0el.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `driver-analytics-web-service.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `s0-9-002-1.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `8820010728-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `cirrus-full-snapshots-track-csv-v1-0-na-prod.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dcqtn1np2a3xz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `vn-adtech-beta-us-east-1-content-metadata.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `logs-insights.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `5512572357-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6881221536-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d36zfztxfflmqo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `events.c.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `d2badvwg0mti9p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `metrics.us-vaametp1.e60.prod.infra.webex.com` | `webex.com` | subdomain | hagezi_ultimate |
| `d3q4tlm7pw29zr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate |
| `id.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `d1f5e6p0r74ryd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dp-rsm-prod.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `d8a69dni6x2i5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `clarity-ingest-eus-sc.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate |
| `dlmr7hpb2buud.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3eksfxlf7bv9h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `news-abroad.vivo.com` | `vivo.com` | subdomain | hagezi_ultimate |
| `newsamericans89.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |
| `m4vt1m0f1f28jiwwlk6u.s3.eu-south-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `8942736627-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `analyticshub.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `6761717329-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |

