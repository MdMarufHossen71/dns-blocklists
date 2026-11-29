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

- Candidates: 3854
- exact popular domain: 2
- subdomain of popular: 3852
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2001 |
| `amazonaws.com` | 737 |
| `xiaomi.com` | 210 |
| `microsoft.com` | 98 |
| `live.com` | 86 |
| `azurewebsites.net` | 60 |
| `mi.com` | 58 |
| `akamaized.net` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 37 |
| `amazon.com` | 36 |
| `apple.com` | 35 |
| `googleapis.com` | 34 |
| `google.com` | 29 |
| `linkedin.com` | 26 |
| `reddit.com` | 21 |
| `azure.com` | 17 |
| `fastly.net` | 17 |
| `spotify.com` | 13 |
| `datadoghq.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `growth-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `d3vsc1wu2k3z85.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2x19ia47o8gwm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `msadsscale.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `telemetry.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro |
| `d1b240xv9h0q8y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dc8na2hxrj29i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dnre5xkn2r25r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2bs5vtcw2lxsv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `sp-analytics.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1lky2ntb9ztpd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d31o2k8hutiibd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `snowplow-collector-alb-155479096.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dzcx04lyk9hjp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d12tu1kocp8e8u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2cqjjokdc31wb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `pgtus1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `perf.store.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro |
| `pgtus6-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `instaread-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3pi0tys5sdysl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d39iocnrk5rxnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `snowplow-collector-lb-756545761.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dyf08yha87tii.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `analytics.pgncs.notion.so` | `notion.so` | subdomain | hagezi_pro |
| `d2rx475ezvxy0h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `telemetry.dropbox.com` | `dropbox.com` | subdomain | hagezi_pro |
| `sentry-external-alb-1519094430.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `app-analytics-978814483201.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `cache.datamart.windows.com` | `windows.com` | subdomain | hagezi_pro |
| `deo-dlab-health-metric-service-global.ana-deo-poe-p01.gcp.bestbuy.com` | `bestbuy.com` | subdomain | hagezi_pro |
| `d3tfz9q9zlwk84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `extranet.eu-east-1.miui-l7-feedback.c7qiwffdmn.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `kmwatsonc.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `pgteu1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `usdclog-1571272846.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d16u4nxze4xw1c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ls.srvcs.tumblr.com` | `tumblr.com` | subdomain | hagezi_pro |
| `analytics.gitlab.com` | `gitlab.com` | subdomain | hagezi_pro |
| `dc9xwpjprguup.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7741
- exact popular domain: 2
- subdomain of popular: 7739
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2570 |
| `amazonaws.com` | 1897 |
| `googleapis.com` | 566 |
| `xiaomi.com` | 272 |
| `azure.com` | 233 |
| `azurewebsites.net` | 188 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 100 |
| `live.com` | 97 |
| `akamaized.net` | 89 |
| `google.com` | 76 |
| `mi.com` | 71 |
| `amazon.com` | 69 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `ulp1p-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `8681730748-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `bz6prdapp01-canary.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `marketingplatform.google.com` | `google.com` | subdomain | adrules_china, anti_ad_china, steven_black |
| `pgtus6-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `instaread-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1obh3sfse4zfc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `public-redirect-1762446342528308100.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `d2rx475ezvxy0h.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `faro-receiver-prod.fbfb.live.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d26293160n38c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `rum.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `peoplestackwebexperiments-pa.clients6.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `alertsatwork.americanexpress.com` | `americanexpress.com` | subdomain | adrules_china, anti_ad_china |
| `pairade-background.s3.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `usdclog-1571272846.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d16u4nxze4xw1c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `hk2sch130021842.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `ls.srvcs.tumblr.com` | `tumblr.com` | subdomain | abpvn, adguard_dns_filter, hagezi_ultimate, oisd_big, steven_black |
| `api-click-2015087724.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `location.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `svcs.ebay.com` | `ebay.com` | subdomain | onehosts_xtra |
| `0914.global.ssl.fastly.net` | `fastly.net` | subdomain | onehosts_xtra |
| `instantmessaging-pa.clients6.google.com` | `google.com` | subdomain | onehosts_xtra |
| `ln1prdapp02-canary.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `prod-analytics-events-lb-1831464947.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `d1voskqidohxxs.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `socialuserlocation.googleapis.com` | `googleapis.com` | subdomain | onehosts_xtra |
| `www.internet.apps.samsung.com` | `samsung.com` | subdomain | onehosts_xtra |
| `pgteu1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `gtm.firefox.com` | `firefox.com` | subdomain | hagezi_ultimate |
| `metrics-fe-eu1.hubspot.com` | `hubspot.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `stat.www.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d1f52ha44xvggk.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d3svxlu1oafo86.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `road-runner-preview.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `5222739889-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dbw7j2q14is6l.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `dv2m1uumnsgtu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d317dmr0whummx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |

## family

- Candidates: 5920
- exact popular domain: 6
- subdomain of popular: 5914
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2740 |
| `amazonaws.com` | 1205 |
| `googleapis.com` | 493 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 134 |
| `microsoft.com` | 121 |
| `live.com` | 87 |
| `azure.com` | 68 |
| `fastly.net` | 67 |
| `mi.com` | 58 |
| `akamaized.net` | 46 |
| `google.com` | 42 |
| `tiktok.com` | 42 |
| `amazon.com` | 41 |
| `apple.com` | 39 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `epicgames.com` | 22 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2fh4wjtzvhqti.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `verification-810114-c8de270e.s3.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `8681730748-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `telemetry.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro_plus |
| `d1b240xv9h0q8y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `dc8na2hxrj29i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1lky2ntb9ztpd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `pgtus6-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `instaread-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2fx04ybqtzv61.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `z9ckwycnhdwj.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `d39iocnrk5rxnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `public-redirect-1762446342528308100.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `dyf08yha87tii.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2rx475ezvxy0h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `faro-receiver-prod.fbfb.live.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus |
| `deo-dlab-health-metric-service-global.ana-deo-poe-p01.gcp.bestbuy.com` | `bestbuy.com` | subdomain | hagezi_pro_plus |
| `kmwatsonc.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `pgteu1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `usdclog-1571272846.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d16u4nxze4xw1c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ls.srvcs.tumblr.com` | `tumblr.com` | subdomain | hagezi_pro_plus |
| `location.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `5372580367-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `dc9xwpjprguup.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2hdftda2e9yua.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `tracking.hubspot.com` | `hubspot.com` | subdomain | hagezi_pro_plus |
| `tb.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `mantual.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d18ql5xgy7gz3p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `collector-proxy-alb-1422516912.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d17razj7klcrmv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `ieonlinews.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d1tqp15egmc1qo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d2bbq3twedfo2f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1nk4exgclz1oi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `newkste01a8f.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1voskqidohxxs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2ei3pn5qbemvt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3jjyqr6v5bh5n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |

## lite

- Candidates: 3219
- exact popular domain: 0
- subdomain of popular: 3219
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1982 |
| `amazonaws.com` | 578 |
| `xiaomi.com` | 71 |
| `mi.com` | 50 |
| `azurewebsites.net` | 45 |
| `samsung.com` | 40 |
| `microsoft.com` | 39 |
| `tiktok.com` | 36 |
| `akamaized.net` | 29 |
| `newrelic.com` | 20 |
| `apple.com` | 19 |
| `reddit.com` | 19 |
| `amazon.com` | 17 |
| `azure.com` | 15 |
| `fastly.net` | 15 |
| `google.com` | 14 |
| `datadoghq.com` | 9 |
| `ebay.com` | 8 |
| `googleapis.com` | 8 |
| `hubspot.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3vsc1wu2k3z85.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2x19ia47o8gwm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `msadsscale.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `telemetry.mozilla.org` | `mozilla.org` | subdomain | hagezi_normal |
| `d1b240xv9h0q8y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dc8na2hxrj29i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dnre5xkn2r25r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2bs5vtcw2lxsv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1lky2ntb9ztpd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d31o2k8hutiibd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `snowplow-collector-alb-155479096.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dzcx04lyk9hjp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d12tu1kocp8e8u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2cqjjokdc31wb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `perf.store.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_normal |
| `instaread-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3pi0tys5sdysl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d39iocnrk5rxnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `snowplow-collector-lb-756545761.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dyf08yha87tii.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `analytics.pgncs.notion.so` | `notion.so` | subdomain | hagezi_normal |
| `d2rx475ezvxy0h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `telemetry.dropbox.com` | `dropbox.com` | subdomain | hagezi_normal |
| `app-analytics-978814483201.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `deo-dlab-health-metric-service-global.ana-deo-poe-p01.gcp.bestbuy.com` | `bestbuy.com` | subdomain | hagezi_normal |
| `d3tfz9q9zlwk84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `usdclog-1571272846.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d16u4nxze4xw1c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ls.srvcs.tumblr.com` | `tumblr.com` | subdomain | hagezi_normal |
| `analytics.gitlab.com` | `gitlab.com` | subdomain | hagezi_normal |
| `dc9xwpjprguup.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `tracking.hubspot.com` | `hubspot.com` | subdomain | hagezi_normal |
| `ad.rus.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d1ktmtailsv07c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d18ql5xgy7gz3p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dojx47ab4dyxi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dzt3uyxd69um2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1mib12jcgwmnv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d17c5vf4t6okfg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d17razj7klcrmv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4511
- exact popular domain: 2
- subdomain of popular: 4509
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2127 |
| `amazonaws.com` | 983 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 124 |
| `microsoft.com` | 120 |
| `live.com` | 87 |
| `azure.com` | 65 |
| `mi.com` | 58 |
| `googleapis.com` | 49 |
| `akamaized.net` | 45 |
| `tiktok.com` | 42 |
| `amazon.com` | 40 |
| `google.com` | 39 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `epicgames.com` | 22 |
| `fastly.net` | 22 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `growth-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d3vsc1wu2k3z85.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2x19ia47o8gwm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `alb-prod-invenio-1916515004.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `pro-stories.snapchat.com` | `snapchat.com` | subdomain | hagezi_pro_plus |
| `msadsscale.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `telemetry.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro_plus |
| `d1b240xv9h0q8y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `dc8na2hxrj29i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dnre5xkn2r25r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2bs5vtcw2lxsv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `sp-analytics.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1lky2ntb9ztpd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d31o2k8hutiibd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `snowplow-collector-alb-155479096.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dzcx04lyk9hjp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d12tu1kocp8e8u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2cqjjokdc31wb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `pgtus1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `perf.store.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus |
| `pgtus6-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `collect-prd-alb-539115803.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `instaread-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3pi0tys5sdysl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dfp-ads.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d39iocnrk5rxnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `snowplow-collector-lb-756545761.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dyf08yha87tii.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `analytics.pgncs.notion.so` | `notion.so` | subdomain | hagezi_pro_plus |
| `d2rx475ezvxy0h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `sgtm-eurocircuits-tagging-server.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `faro-receiver-prod.fbfb.live.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus |
| `telemetry.dropbox.com` | `dropbox.com` | subdomain | hagezi_pro_plus |
| `sentry-external-alb-1519094430.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `crash-stats.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro_plus |
| `gocart-web-prod-ue1-alb-1461435473.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `app-analytics-978814483201.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `deo-dlab-health-metric-service-global.ana-deo-poe-p01.gcp.bestbuy.com` | `bestbuy.com` | subdomain | hagezi_pro_plus |
| `d3tfz9q9zlwk84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `extranet.eu-east-1.miui-l7-feedback.c7qiwffdmn.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 2242
- exact popular domain: 0
- subdomain of popular: 2242
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1389 |
| `googleapis.com` | 444 |
| `amazonaws.com` | 359 |
| `azurewebsites.net` | 18 |
| `substack.com` | 8 |
| `slack.com` | 5 |
| `zendesk.com` | 5 |
| `azure.com` | 4 |
| `okta.com` | 2 |
| `tumblr.com` | 2 |
| `akamaized.net` | 1 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `sentry.io` | 1 |
| `spotify.com` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `verification-810114-c8de270e.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `8681730748-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1b240xv9h0q8y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1lky2ntb9ztpd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `z9ckwycnhdwj.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `public-redirect-1762446342528308100.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d2rx475ezvxy0h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `5372580367-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dc9xwpjprguup.cloudfront.net` | `cloudfront.net` | subdomain | shadowwhisperer_malware |
| `fd9slwdbs3dr.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d18ql5xgy7gz3p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d17razj7klcrmv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2bbq3twedfo2f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1voskqidohxxs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2ei3pn5qbemvt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `bark-android-media.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, stalkerware |
| `d1f52ha44xvggk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `5222739889-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dv2m1uumnsgtu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1bevsqehy4npt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1wd81rzdci3ru.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `zr7-dx0vnxm1zpikvqzr.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d1ac2du043ydir.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `da327va27j0hh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1t0y44clmni6x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `5521668789-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `e24892610.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `h0j99c1ka032mamd84hd.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d2fo9yh31da4qi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d2g6dhcga4weul.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3gaegctu6cvoa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `remit-notification.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `ec2-18-209-168-198.compute-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `1231517347-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1aukpqf83rqhe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2m785nxw66jui.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `bee-apps.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d1aa9f6zukqylf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2nrdy2pg3k168.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `ddmuiijrdvv0s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |

## ultimate

- Candidates: 6074
- exact popular domain: 2
- subdomain of popular: 6072
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2383 |
| `amazonaws.com` | 1559 |
| `googleapis.com` | 550 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 161 |
| `microsoft.com` | 97 |
| `live.com` | 91 |
| `apple.com` | 66 |
| `azure.com` | 65 |
| `mi.com` | 60 |
| `akamaized.net` | 58 |
| `google.com` | 49 |
| `amazon.com` | 47 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `fastly.net` | 26 |
| `hubspot.com` | 26 |
| `reddit.com` | 26 |
| `epicgames.com` | 23 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `verification-810114-c8de270e.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `ulp1p-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `8681730748-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `telemetry.mozilla.org` | `mozilla.org` | subdomain | hagezi_ultimate |
| `d1b240xv9h0q8y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `dc8na2hxrj29i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1lky2ntb9ztpd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `pgtus6-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `instaread-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1obh3sfse4zfc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `z9ckwycnhdwj.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d39iocnrk5rxnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `public-redirect-1762446342528308100.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dyf08yha87tii.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2rx475ezvxy0h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `faro-receiver-prod.fbfb.live.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_ultimate |
| `d26293160n38c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `peoplestackwebexperiments-pa.clients6.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `deo-dlab-health-metric-service-global.ana-deo-poe-p01.gcp.bestbuy.com` | `bestbuy.com` | subdomain | hagezi_ultimate |
| `pgteu1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `usdclog-1571272846.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d16u4nxze4xw1c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ls.srvcs.tumblr.com` | `tumblr.com` | subdomain | hagezi_ultimate |
| `location.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `5372580367-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dc9xwpjprguup.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, shadowwhisperer_malware |
| `fd9slwdbs3dr.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `tracking.hubspot.com` | `hubspot.com` | subdomain | hagezi_ultimate |
| `mantual.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d18ql5xgy7gz3p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `collector-proxy-alb-1422516912.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d17razj7klcrmv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `ieonlinews.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `d2bbq3twedfo2f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `newkste01a8f.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1voskqidohxxs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d2ei3pn5qbemvt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d6z72aalekwc3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `pgteu1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `userlocation.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |

