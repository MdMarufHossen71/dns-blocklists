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

- Candidates: 3974
- exact popular domain: 2
- subdomain of popular: 3972
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2018 |
| `amazonaws.com` | 883 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 60 |
| `mi.com` | 58 |
| `samsung.com` | 37 |
| `apple.com` | 36 |
| `tiktok.com` | 36 |
| `amazon.com` | 35 |
| `googleapis.com` | 34 |
| `google.com` | 30 |
| `linkedin.com` | 25 |
| `reddit.com` | 21 |
| `akamaized.net` | 19 |
| `fastly.net` | 17 |
| `azure.com` | 16 |
| `spotify.com` | 15 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `web-matomo-prd-alb-491040886.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d15gt9gwxw5wu0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d5yoctgpv4cpx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `matomo-prod-lb-935143521.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `pza702sv5j421rr6.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d3m8nzcefuqu7h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `adserver-pub1-272492606.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d21gcldn8gp80l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ddmuiijrdvv0s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `gtp-mktg.booking.com` | `booking.com` | subdomain | hagezi_pro |
| `metrics.ol.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro |
| `d26us1doo6mh7f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dyj8pbcnat4xv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `analytics.google.com` | `google.com` | subdomain | hagezi_pro |
| `hb-rollcall.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d26p9ecwyy9zqv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2yjxa7gi6wm99.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1g4493j0tcwvt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d29dbajta0the9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `confiant-integrations.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_pro |
| `d1mbihpm2gncx7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `vn-adtech-beta-us-east-1-ad-quality.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `analytics.atlassian.com` | `atlassian.com` | subdomain | hagezi_pro |
| `beacon.affil.walmart.com` | `walmart.com` | subdomain | hagezi_pro |
| `d7016uqa4s0lw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1nkvehlw5hmj4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `cam-analytics-service-435433079.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dcv4p460uqa46.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `adserver-part-794439753.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dc.di.atlas.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `rum4.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro |
| `dd6zx4ibq538k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `hospital-prod-bucket.s3.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `pgtus3-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `eu-watsonc.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `teams.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `th-miuilog.sms.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d1iz0b4hmb7usn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `nova-collector-1192479543.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d114isgihvajcp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7916
- exact popular domain: 2
- subdomain of popular: 7914
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2554 |
| `amazonaws.com` | 2078 |
| `googleapis.com` | 570 |
| `xiaomi.com` | 240 |
| `azure.com` | 234 |
| `azurewebsites.net` | 197 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 101 |
| `live.com` | 99 |
| `akamaized.net` | 83 |
| `google.com` | 75 |
| `amazon.com` | 73 |
| `mi.com` | 72 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `tiktok.com` | 51 |
| `facebook.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `stats.glb.paypal.com` | `paypal.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `metrics.ol.epicgames.com` | `epicgames.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `etoro-px.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `d3ezl4ajpp2zy8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `tr.iadsdk.apple.com` | `apple.com` | subdomain | abpvn, steven_black |
| `8732970877-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dcv4p460uqa46.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `app.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `58caebff-bugsentrycore-riv-aa3a-751432187.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `mars-logging-dev-malware-scanner-423932848491.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `jioadsweb.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d2ox6x0y9xhicd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d28y1vh96kr872.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d25yl3zz7cfmzs.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `doare-assets.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `yto22prdapp01-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `d39ion77s0ucuz.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `adserver-alb-prod-1154786121.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `dhpikd1t89arn.cloudfront.net` | `cloudfront.net` | subdomain | adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d2s31asn9gp5vl.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `k0b3mnpm7lpls4m8.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big, urlhaus |
| `d18g6t7whf8ejf.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `d2camyomzxmxme.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1z3r0i09bwium.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `dkdi62c415jru.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `c3mini.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d2te5kruq0pvbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, onehosts_xtra, shadowwhisperer_malware |
| `d32lsgj3h46mwk.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `d1i90rzzzswqeg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `sdwan.measure.office.com` | `office.com` | subdomain | onehosts_xtra |
| `d1mj578wat5n4o.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `waw20prdapp01-canary.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `mil20prdapp01-canary.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `rechtstexte.s3.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `7382106622-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1n0oonh8tma0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big |
| `healthy-minds-measure-baselines.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1rszqblq924lq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `mobile-tracker-free.zendesk.com` | `zendesk.com` | subdomain | hagezi_ultimate |
| `aax-eu-dub.amazon.com` | `amazon.com` | subdomain | anti_ad_china, peter_lowe, steven_black |

## family

- Candidates: 6163
- exact popular domain: 6
- subdomain of popular: 6157
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2802 |
| `amazonaws.com` | 1354 |
| `googleapis.com` | 499 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 146 |
| `microsoft.com` | 121 |
| `live.com` | 90 |
| `azure.com` | 70 |
| `fastly.net` | 67 |
| `mi.com` | 58 |
| `amazon.com` | 43 |
| `tiktok.com` | 43 |
| `apple.com` | 40 |
| `google.com` | 40 |
| `akamaized.net` | 39 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `hubspot.com` | 28 |
| `reddit.com` | 26 |
| `epicgames.com` | 16 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `web-matomo-prd-alb-491040886.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `stats.glb.paypal.com` | `paypal.com` | subdomain | hagezi_pro_plus |
| `pza702sv5j421rr6.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `metrics.ol.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus |
| `dyj8pbcnat4xv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d26p9ecwyy9zqv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `confiant-integrations.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_pro_plus |
| `d3ezl4ajpp2zy8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `8732970877-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `dcv4p460uqa46.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `app.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `rum4.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro_plus |
| `d1iz0b4hmb7usn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d114isgihvajcp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `images.commercecloudevents.salesforce.com` | `salesforce.com` | subdomain | hagezi_pro_plus |
| `dp0jdoory277.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `jioadsweb.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `d28y1vh96kr872.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2ox6x0y9xhicd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d25yl3zz7cfmzs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3u598arehftfk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d39ion77s0ucuz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d985a9d2clzq5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `cloudflare-dns.com` | `cloudflare-dns.com` | exact | hagezi_doh_vpn_bypass |
| `adserver-alb-prod-1154786121.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d6ngmdem2y2ft.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `red.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_doh_vpn_bypass |
| `d2qw3kr6rbkb4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d19h5yl4krpzny.cloudfront.net` | `cloudfront.net` | subdomain | shadowwhisperer_malware |
| `d1vp0lv1dmm4hk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `metrics-public-746044028.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3w0arvvki19jt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dzglif4kkvz04.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `dhpikd1t89arn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2s31asn9gp5vl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `huq-query-loggers-europe-west1-32ef7f4bbf54ce27.elb.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `k0b3mnpm7lpls4m8.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `lb-matomo-1328854537.ca-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d18g6t7whf8ejf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2camyomzxmxme.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3406
- exact popular domain: 0
- subdomain of popular: 3406
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1995 |
| `amazonaws.com` | 642 |
| `xiaomi.com` | 157 |
| `mi.com` | 54 |
| `azurewebsites.net` | 48 |
| `microsoft.com` | 48 |
| `samsung.com` | 40 |
| `tiktok.com` | 35 |
| `apple.com` | 21 |
| `newrelic.com` | 20 |
| `reddit.com` | 19 |
| `amazon.com` | 18 |
| `fastly.net` | 16 |
| `google.com` | 16 |
| `akamaized.net` | 15 |
| `azure.com` | 15 |
| `spotify.com` | 10 |
| `googleapis.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `web-matomo-prd-alb-491040886.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d15gt9gwxw5wu0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d5yoctgpv4cpx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `smetrics.bankofamerica.com` | `bankofamerica.com` | subdomain | hagezi_normal |
| `matomo-prod-lb-935143521.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3m8nzcefuqu7h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `adserver-pub1-272492606.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d21gcldn8gp80l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ddmuiijrdvv0s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `gtp-mktg.booking.com` | `booking.com` | subdomain | hagezi_normal |
| `metrics.ol.epicgames.com` | `epicgames.com` | subdomain | hagezi_normal |
| `d26us1doo6mh7f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dyj8pbcnat4xv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `analytics.google.com` | `google.com` | subdomain | hagezi_normal |
| `hb-rollcall.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d26p9ecwyy9zqv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2yjxa7gi6wm99.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1g4493j0tcwvt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d29dbajta0the9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `confiant-integrations.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_normal |
| `d1mbihpm2gncx7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-adtech-beta-us-east-1-ad-quality.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `analytics.atlassian.com` | `atlassian.com` | subdomain | hagezi_normal |
| `beacon.affil.walmart.com` | `walmart.com` | subdomain | hagezi_normal |
| `d7016uqa4s0lw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1nkvehlw5hmj4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `cam-analytics-service-435433079.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dcv4p460uqa46.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `adserver-part-794439753.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dc.di.atlas.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `dd6zx4ibq538k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `th-miuilog.sms.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d1iz0b4hmb7usn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d114isgihvajcp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `jioadsweb.akamaized.net` | `akamaized.net` | subdomain | hagezi_normal |
| `d28y1vh96kr872.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2ox6x0y9xhicd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d25yl3zz7cfmzs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3u598arehftfk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `exitsplash.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |

## pro

- Candidates: 4705
- exact popular domain: 2
- subdomain of popular: 4703
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2163 |
| `amazonaws.com` | 1114 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 136 |
| `microsoft.com` | 120 |
| `live.com` | 90 |
| `azure.com` | 67 |
| `mi.com` | 58 |
| `googleapis.com` | 49 |
| `tiktok.com` | 43 |
| `amazon.com` | 42 |
| `akamaized.net` | 38 |
| `apple.com` | 38 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `hubspot.com` | 28 |
| `reddit.com` | 25 |
| `fastly.net` | 22 |
| `epicgames.com` | 16 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `web-matomo-prd-alb-491040886.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d15gt9gwxw5wu0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `stats.glb.paypal.com` | `paypal.com` | subdomain | hagezi_pro_plus |
| `pza702sv5j421rr6.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d3m8nzcefuqu7h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adserver-pub1-272492606.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ddmuiijrdvv0s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `metrics.ol.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus |
| `dyj8pbcnat4xv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `jacca-ads.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d26p9ecwyy9zqv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d29dbajta0the9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `confiant-integrations.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_pro_plus |
| `d3ezl4ajpp2zy8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-us-east-1-ad-quality.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `beacon.affil.walmart.com` | `walmart.com` | subdomain | hagezi_pro_plus |
| `cam-analytics-service-435433079.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dcv4p460uqa46.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `app.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `rum4.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro_plus |
| `hospital-prod-bucket.s3.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `pgtus3-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `eu-watsonc.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d1iz0b4hmb7usn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `k8s-bugly-buglyweb-36bef48c1d-7cacff39d44c563f.elb.us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d114isgihvajcp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `images.commercecloudevents.salesforce.com` | `salesforce.com` | subdomain | hagezi_pro_plus |
| `jioadsweb.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `d28y1vh96kr872.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2ox6x0y9xhicd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d25yl3zz7cfmzs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3u598arehftfk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d39ion77s0ucuz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1k3dpebxhgqjc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d985a9d2clzq5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3cl7ldsgbm5qu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1f1lqyq09pe4q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adserver-alb-prod-1154786121.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3riqarbejqwzm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `gqs7ohgm09537kv.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |

## security

- Candidates: 1197
- exact popular domain: 0
- subdomain of popular: 1197
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `amazonaws.com` | 514 |
| `googleapis.com` | 449 |
| `cloudfront.net` | 187 |
| `azurewebsites.net` | 17 |
| `substack.com` | 8 |
| `zendesk.com` | 6 |
| `slack.com` | 5 |
| `azure.com` | 4 |
| `tumblr.com` | 2 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `monday.com` | 1 |
| `sentry.io` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `pza702sv5j421rr6.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d32tpl7xt7175h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `8732970877-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `doare-assets.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d19h5yl4krpzny.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d27qdop2sa027t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `slimzyss.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `k0b3mnpm7lpls4m8.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `dkdi62c415jru.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `d2te5kruq0pvbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `7382106622-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8992909857-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2nz6secq3489l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d39xdw70idetkz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d3ahinqqx1dy5v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d15mawx0xveem1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `0x00000000000.substack.com` | `substack.com` | subdomain | hagezi_tif, ublock_badware |
| `6020129533-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6570615902-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9591421725-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `newkste46bba.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `3bhqm9jw1wkgdf.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `8971884997-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dv25cfe4fmu5k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `6783194258-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8522399666-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `bc3tfhwa92fhdz1g.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `uihguxda893-uy-zns3i.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `9tz631ay0bju.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `tajgx3wulxxhf14lzhqu.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `5532412237-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9562248514-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `verification-859274-418c73e5.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d3s44k86ttheoh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `skyprep-filepicker-uploads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d8lmy5wyiokrq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `spc-runtimes.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, stalkerware |
| `safe-recover.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `ebikein.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `1133104437-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 6255
- exact popular domain: 2
- subdomain of popular: 6253
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2364 |
| `amazonaws.com` | 1746 |
| `googleapis.com` | 554 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 174 |
| `microsoft.com` | 96 |
| `live.com` | 93 |
| `apple.com` | 67 |
| `azure.com` | 67 |
| `mi.com` | 61 |
| `akamaized.net` | 53 |
| `amazon.com` | 50 |
| `google.com` | 48 |
| `linkedin.com` | 47 |
| `tiktok.com` | 46 |
| `samsung.com` | 37 |
| `hubspot.com` | 31 |
| `fastly.net` | 26 |
| `reddit.com` | 26 |
| `epicgames.com` | 23 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `web-matomo-prd-alb-491040886.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `stats.glb.paypal.com` | `paypal.com` | subdomain | hagezi_ultimate |
| `pza702sv5j421rr6.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `metrics.ol.epicgames.com` | `epicgames.com` | subdomain | hagezi_ultimate |
| `dyj8pbcnat4xv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d32tpl7xt7175h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d26p9ecwyy9zqv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `confiant-integrations.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_ultimate |
| `d3ezl4ajpp2zy8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `8732970877-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dcv4p460uqa46.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `app.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `rum4.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate |
| `d1iz0b4hmb7usn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `mars-logging-dev-malware-scanner-423932848491.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d114isgihvajcp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `tag-plus-bucket-for-distribution.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `images.commercecloudevents.salesforce.com` | `salesforce.com` | subdomain | hagezi_ultimate |
| `jioadsweb.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `d28y1vh96kr872.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2ox6x0y9xhicd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d25yl3zz7cfmzs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3u598arehftfk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `doare-assets.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d39ion77s0ucuz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d985a9d2clzq5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `adserver-alb-prod-1154786121.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d19h5yl4krpzny.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d27qdop2sa027t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `metrics-public-746044028.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3w0arvvki19jt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `slimzyss.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `dhpikd1t89arn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2s31asn9gp5vl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `huq-query-loggers-europe-west1-32ef7f4bbf54ce27.elb.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `k0b3mnpm7lpls4m8.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `lb-matomo-1328854537.ca-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d18g6t7whf8ejf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2camyomzxmxme.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1z3r0i09bwium.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |

