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

- Candidates: 3865
- exact popular domain: 2
- subdomain of popular: 3863
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2002 |
| `amazonaws.com` | 745 |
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
| `googleapis.com` | 35 |
| `google.com` | 29 |
| `linkedin.com` | 26 |
| `reddit.com` | 21 |
| `azure.com` | 17 |
| `fastly.net` | 17 |
| `datadoghq.com` | 12 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d22rmxeq48r37j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `unagi.amazon.com` | `amazon.com` | subdomain | hagezi_pro |
| `images.ssbusiness.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `d3hfiiy55cbi5t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1gpi088t70qaf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `pixel.facebook.com` | `facebook.com` | subdomain | hagezi_pro |
| `dk45agakx3yfl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ppc-powerpoint-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `dh8azcl753e1e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `appsgrowthpromo-pa.clients6.google.com` | `google.com` | subdomain | hagezi_pro |
| `ads-1821218336.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3p260grk3npik.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2o5idwacg3gyw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3qyjzkrkuj7me.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `conf-sg-dc.heytapdl.com.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro |
| `tracking.apac.business.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `ana-collector-alb-us-iron-1456091674.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d37dzu39aqhuxu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d21uwl37pca4oi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d7po8h5dek3wm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `alb-matomo-328178847.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `ads-mspremium-io-1878973238.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `nw-umwatson.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `tracking.smartbusiness.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `d2tkdzior84vck.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3o92sis0yji3x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `metrics-public-746044028.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `vn-adtech-prod-us-east-1-tap-automation.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `hubble-se-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1ros97qkrwjf5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `o5uzyv8w73ct1tc.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `ad-interactions-prod-lb-1426714899.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `td-collector-1604539836.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1o5qsee7g1r89.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d27x580xb9ao1l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3u5zn5k9864p0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `syndication.x.com` | `x.com` | subdomain | hagezi_pro |
| `d188m5xxcpvuue.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ukc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `schibsted-test-cookietracking.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7987
- exact popular domain: 2
- subdomain of popular: 7985
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2630 |
| `amazonaws.com` | 1901 |
| `googleapis.com` | 566 |
| `xiaomi.com` | 272 |
| `azure.com` | 234 |
| `epicgames.com` | 196 |
| `azurewebsites.net` | 193 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 101 |
| `live.com` | 97 |
| `akamaized.net` | 88 |
| `google.com` | 76 |
| `mi.com` | 71 |
| `amazon.com` | 69 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 49 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d1gpi088t70qaf.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `hk2sch130021523.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `dk45agakx3yfl.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `d1si6ldb6gyd6v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dh8azcl753e1e.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `ams-ads-creative-assets-na.s3.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `mypa-in-prop.americanexpress.com` | `americanexpress.com` | subdomain | adrules_china, anti_ad_china |
| `ana-collector-alb-us-iron-1456091674.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `alb-matomo-328178847.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `8992548939-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `pn-tracking-bak.onetrack.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `mplab-metrics.s3-website-us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `logagent-rum-1666438889.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `8862827919-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `vn-pdn-beta-eu-west-1-media-metrics.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3vnm1492fpnm2.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `pgteu1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d3riqarbejqwzm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate |
| `perfopsrumapi.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `stats-opencmp-net-1497909053.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `posthog-lb-1912848078.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `metrics.heroku.com` | `heroku.com` | subdomain | onehosts_xtra |
| `playmoviesdfe-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `data.account.paypal.com` | `paypal.com` | subdomain | adguard_dns_filter, adrules_china |
| `d29mhxfd390ueb.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `app-analytics-978814483201.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d11p7gi4d9x2s0.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `probe.icloud.com` | `icloud.com` | subdomain | hagezi_ultimate |
| `llhls-aka.livetech.shopee.co.th.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `fp-global-cdn.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `internal-sentry-ee-prod-1612776887.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dms7yqhyczmjt.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `idmb.register.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | onehosts_xtra |
| `smetrics.nintendo.com` | `nintendo.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, onehosts_xtra, steven_black |
| `eu-mobile.events.data.microsoft.com` | `microsoft.com` | subdomain | adrules_china, turkish_ad_hosts |
| `firehose.ap-northeast-2.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `d35eux0j7ldw19.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big |
| `banno-sentry-production.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d1t38ngzzazukx.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d2adxpv8ev13tq.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |

## family

- Candidates: 6105
- exact popular domain: 6
- subdomain of popular: 6099
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2739 |
| `amazonaws.com` | 1209 |
| `googleapis.com` | 494 |
| `xiaomi.com` | 209 |
| `epicgames.com` | 191 |
| `azurewebsites.net` | 141 |
| `microsoft.com` | 121 |
| `live.com` | 87 |
| `azure.com` | 70 |
| `fastly.net` | 68 |
| `mi.com` | 58 |
| `akamaized.net` | 46 |
| `google.com` | 42 |
| `tiktok.com` | 42 |
| `amazon.com` | 41 |
| `apple.com` | 39 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d28h1flxbenozp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d1gpi088t70qaf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `pixel.facebook.com` | `facebook.com` | subdomain | hagezi_pro_plus |
| `dk45agakx3yfl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `dh8azcl753e1e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3datu1h969nts.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `ana-collector-alb-us-iron-1456091674.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1ymdb2ohwfdof.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `alb-matomo-328178847.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `trackingservice.monday.com` | `monday.com` | subdomain | hagezi_urlshortener |
| `8992548939-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `ad-interactions-prod-lb-1426714899.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d27x580xb9ao1l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `gtm.firefox.com` | `firefox.com` | subdomain | hagezi_pro_plus |
| `mplab-metrics.s3-website-us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `logagent-rum-1666438889.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `8862827919-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d2wpknqle9nuv8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dmh2vhxzf0tuf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `vn-pdn-beta-eu-west-1-media-metrics.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `shagmag-media-2.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | steven_black_porn |
| `d3vnm1492fpnm2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `l4-logs-http-rum-pub-s0-7d264be627ade923.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `pgteu1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `d3riqarbejqwzm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `fcmatch.youtube.com` | `youtube.com` | subdomain | hagezi_pro_plus |
| `stats-opencmp-net-1497909053.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `posthog-lb-1912848078.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `prod-pod7-dvc-telemetry-podlbalb-926562891.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d29mhxfd390ueb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d18yn3h2k3dyqc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `app-analytics-978814483201.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d11p7gi4d9x2s0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `llhls-aka.livetech.shopee.co.th.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `internal-sentry-ee-prod-1612776887.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dms7yqhyczmjt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ts-wn-log-bmggb9bcacbsd6df.westus-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `ads-img.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro_plus, peter_lowe |
| `eu-mobile.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d35eux0j7ldw19.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3234
- exact popular domain: 0
- subdomain of popular: 3234
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1983 |
| `amazonaws.com` | 590 |
| `xiaomi.com` | 70 |
| `mi.com` | 48 |
| `azurewebsites.net` | 45 |
| `samsung.com` | 40 |
| `microsoft.com` | 39 |
| `tiktok.com` | 36 |
| `akamaized.net` | 30 |
| `newrelic.com` | 20 |
| `apple.com` | 19 |
| `reddit.com` | 19 |
| `amazon.com` | 17 |
| `azure.com` | 15 |
| `fastly.net` | 15 |
| `google.com` | 14 |
| `datadoghq.com` | 9 |
| `googleapis.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d22rmxeq48r37j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `images.ssbusiness.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `d3hfiiy55cbi5t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1gpi088t70qaf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `pixel.facebook.com` | `facebook.com` | subdomain | hagezi_normal |
| `dk45agakx3yfl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dh8azcl753e1e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads-1821218336.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3p260grk3npik.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2o5idwacg3gyw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3qyjzkrkuj7me.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `conf-sg-dc.heytapdl.com.akamaized.net` | `akamaized.net` | subdomain | hagezi_normal |
| `tracking.apac.business.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `ana-collector-alb-us-iron-1456091674.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d37dzu39aqhuxu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d21uwl37pca4oi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d7po8h5dek3wm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `alb-matomo-328178847.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `ads-mspremium-io-1878973238.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `tracking.smartbusiness.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `d2tkdzior84vck.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3o92sis0yji3x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `metrics-public-746044028.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `vn-adtech-prod-us-east-1-tap-automation.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `hubble-se-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1ros97qkrwjf5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ad-interactions-prod-lb-1426714899.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `td-collector-1604539836.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1o5qsee7g1r89.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d27x580xb9ao1l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3u5zn5k9864p0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d188m5xxcpvuue.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `schibsted-test-cookietracking.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `logagent-rum-1666438889.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2j71mqxljhlck.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `w3-reporting.reddit.com` | `reddit.com` | subdomain | hagezi_normal |
| `rddiagnostics-g-gb-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `sgp-ads-heytapmobile-pubgw-344151928.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2wpknqle9nuv8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `shqmetrics.sony.com` | `sony.com` | subdomain | hagezi_normal |

## pro

- Candidates: 4697
- exact popular domain: 2
- subdomain of popular: 4695
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2126 |
| `amazonaws.com` | 988 |
| `xiaomi.com` | 209 |
| `epicgames.com` | 191 |
| `azurewebsites.net` | 131 |
| `microsoft.com` | 120 |
| `live.com` | 87 |
| `azure.com` | 67 |
| `mi.com` | 58 |
| `googleapis.com` | 50 |
| `akamaized.net` | 45 |
| `tiktok.com` | 42 |
| `amazon.com` | 40 |
| `google.com` | 39 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `fastly.net` | 23 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d22rmxeq48r37j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `unagi.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `images.ssbusiness.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `d3hfiiy55cbi5t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1gpi088t70qaf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `pixel.facebook.com` | `facebook.com` | subdomain | hagezi_pro_plus |
| `dk45agakx3yfl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `ppc-powerpoint-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `dh8azcl753e1e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `appsgrowthpromo-pa.clients6.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `ads-1821218336.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3p260grk3npik.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2o5idwacg3gyw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3qyjzkrkuj7me.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `conf-sg-dc.heytapdl.com.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `tracking.apac.business.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `ana-collector-alb-us-iron-1456091674.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d37dzu39aqhuxu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d21uwl37pca4oi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d7po8h5dek3wm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `mssdk.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `alb-matomo-328178847.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ads-mspremium-io-1878973238.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `nw-umwatson.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `notifications-ueeshp-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `tracking.smartbusiness.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `d2tkdzior84vck.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3o92sis0yji3x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `metrics-public-746044028.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `vn-adtech-prod-us-east-1-tap-automation.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `hubble-se-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1ros97qkrwjf5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `o5uzyv8w73ct1tc.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ad-interactions-prod-lb-1426714899.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `td-collector-1604539836.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1o5qsee7g1r89.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d27x580xb9ao1l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3u5zn5k9864p0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `syndication.x.com` | `x.com` | subdomain | hagezi_pro_plus |
| `d188m5xxcpvuue.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 2311
- exact popular domain: 0
- subdomain of popular: 2311
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1456 |
| `googleapis.com` | 444 |
| `amazonaws.com` | 360 |
| `azurewebsites.net` | 19 |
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
| `d1gpi088t70qaf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dk45agakx3yfl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1si6ldb6gyd6v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dh8azcl753e1e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `8992548939-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d27x580xb9ao1l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `8862827919-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dtwq1mz6skqlr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d3vnm1492fpnm2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3riqarbejqwzm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d29mhxfd390ueb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d11p7gi4d9x2s0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1t38ngzzazukx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `8971696511-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2dzy45qo641nc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d21f25e9uvddd7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `gimp.zendesk.com` | `zendesk.com` | subdomain | scamblocklist |
| `dydjjnnjg7jeb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1k3dpebxhgqjc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `z55gxbf0bb.execute-api.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `webmail-revalidate795398384.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `usps-vmts.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army |
| `dsuyzexj3sqn9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1j1m9awq6n3x3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `9930541982-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1nkvehlw5hmj4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `roundcubewebmailupgrade77435.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7681774863-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `df0pmigc8xs70.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `ec2-3-238-75-201.compute-1.amazonaws.com` | `amazonaws.com` | subdomain | dandelion_antimalware |
| `dg1hnq7fg2apk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `ddixfspl.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d2elslrg1qbcem.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `elcore-api.azurewebsites.net` | `azurewebsites.net` | subdomain | stalkerware |
| `8942737822-biura.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2zur9cc2gf1tx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d6b5l57v7lxns.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `email-verlification-notice-129188-6f60cdda.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d12e9f83wyj0ww.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1f5r3d462eit5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |

## ultimate

- Candidates: 6328
- exact popular domain: 2
- subdomain of popular: 6326
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2442 |
| `amazonaws.com` | 1569 |
| `googleapis.com` | 550 |
| `xiaomi.com` | 209 |
| `epicgames.com` | 193 |
| `azurewebsites.net` | 169 |
| `microsoft.com` | 97 |
| `live.com` | 91 |
| `apple.com` | 67 |
| `azure.com` | 67 |
| `mi.com` | 60 |
| `akamaized.net` | 57 |
| `google.com` | 49 |
| `amazon.com` | 47 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `fastly.net` | 27 |
| `hubspot.com` | 26 |
| `reddit.com` | 26 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d1gpi088t70qaf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `dk45agakx3yfl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d1si6ldb6gyd6v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dh8azcl753e1e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `ana-collector-alb-us-iron-1456091674.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `alb-matomo-328178847.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `8992548939-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `pn-tracking-bak.onetrack.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `mplab-metrics.s3-website-us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `logagent-rum-1666438889.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `8862827919-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `vn-pdn-beta-eu-west-1-media-metrics.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3vnm1492fpnm2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `pgteu1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `d3riqarbejqwzm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate |
| `perfopsrumapi.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `stats-opencmp-net-1497909053.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `posthog-lb-1912848078.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `playmoviesdfe-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d29mhxfd390ueb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `app-analytics-978814483201.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d11p7gi4d9x2s0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `probe.icloud.com` | `icloud.com` | subdomain | hagezi_ultimate |
| `llhls-aka.livetech.shopee.co.th.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `fp-global-cdn.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `internal-sentry-ee-prod-1612776887.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dms7yqhyczmjt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d35eux0j7ldw19.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `banno-sentry-production.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1t38ngzzazukx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `partnerad.l.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `d1k3dpebxhgqjc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d34z52lz2jji1t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `stat.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `analytics-santander-co-uk-378667789.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d38hmgjgf0kofx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `client-telemetry.roblox.com` | `roblox.com` | subdomain | hagezi_ultimate |
| `d1zchjxt6i84hj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `webmail-revalidate795398384.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `usps-vmts.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army |

