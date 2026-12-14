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

- Candidates: 3779
- exact popular domain: 2
- subdomain of popular: 3777
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2000 |
| `amazonaws.com` | 707 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 63 |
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
| `datadoghq.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `secured-pdf.s3.ca-central-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `d1r27qvpjiaqj3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3tfz9q9zlwk84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2483bverkkvsp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `snowplow-225584898.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `gr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `adth-tm-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dcdhb6nl9plwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3qk9u6c2k2cid.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `web-matomo-prd-alb-491040886.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2dpni913sh8cs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2n2qdkjbbe2l7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1zzcae3f37dfx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3mcf0n3hvvfk4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `publicationgroup.substack.com` | `substack.com` | subdomain | hagezi_pro |
| `d1pdf4c3hchi80.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `sentry-1690731577.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1bioqbsunwnrb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1vg5xiq7qffdj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `pgteu1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `dsh7ky7308k4b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `firebaselogging.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `d2dsya5bkwoi1u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `extranet.ap-south-1.miui-l7-feedback.y5qvxdjy6g.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `dmmzkfd82wayn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `mailmunch.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2xxqqn3tj9nf3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1pplo45p828lj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d10fhz7gnk5369.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2cli4kgl5uxre.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `duerzc3hf5let.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `cr.lpx-analytics-p01-central1.bbyus-ana-inspire-p01.ana-inspire-p01.gcp.bestbuy.com` | `bestbuy.com` | subdomain | hagezi_pro |
| `d20nuqz94uw3np.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1hnmxbg6rp2o6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `desgao1zt7irn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3eub2e21dc6h0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d30s0lx1onfwyh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `userid.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `uconnect-alb-greylabel-1511792371.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2vmavw0uawm2t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7624
- exact popular domain: 2
- subdomain of popular: 7622
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2522 |
| `amazonaws.com` | 1857 |
| `googleapis.com` | 571 |
| `xiaomi.com` | 240 |
| `azure.com` | 232 |
| `azurewebsites.net` | 189 |
| `microsoft.com` | 177 |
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
| `8792504937-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `gr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `dcdhb6nl9plwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1hnmxbg6rp2o6.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `hb-targa.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `userid.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `tagging-srv-dpezgegrg6g9e5hq.germanywestcentral-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `finalcut-camera-events.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `sdkconfig.rus.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `be-at-home.s3.ap-northeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `r3zoen8vxvsr5mygyezm.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `7382031522-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d22v2nmahyeg2a.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `conversions-config.reddit.com` | `reddit.com` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `smetrics.flex.amazon.com` | `amazon.com` | subdomain | adrules_china, anti_ad_china |
| `outlokmailng.netlify.com` | `netlify.com` | subdomain | oisd_big |
| `dualstack.mobilelog-815192672.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3d0wndor0l4xe.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `kinesis.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `iotanalytics.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3ip4t8fp90x81.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `peso-1422535133.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `analytics-gameservices-prod-403338407028.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `countly-pf-alb-1209451045.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d5onopbfw009h.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `vwonwkaqvq-a.global.ssl.fastly.net` | `fastly.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `firebaseinstallations.googleapis.com` | `googleapis.com` | subdomain | onehosts_xtra |
| `dezf3o8j9jdt6.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra, youslist |
| `d18yyyqht609b0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `prod-telemetry-10-archive.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `unagi-eu-central-1.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `bee-apps.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, hagezi_ultimate |
| `login-microsoftonline-com-sharepoint-1ba18c8784584785748584584.netlify.com` | `netlify.com` | subdomain | oisd_big |
| `swtc-gtm-serverside-tagging.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `dyn-beacon.akamaized.net` | `akamaized.net` | subdomain | steven_black |
| `d1igvjcl1gjs62.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `us4-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `chromecontentsuggestions-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `analyticssuitefrontend-pa.clients6.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `d24cze5sab2jwg.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |

## family

- Candidates: 5855
- exact popular domain: 6
- subdomain of popular: 5849
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2729 |
| `amazonaws.com` | 1179 |
| `googleapis.com` | 499 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 139 |
| `microsoft.com` | 122 |
| `live.com` | 89 |
| `azure.com` | 68 |
| `fastly.net` | 65 |
| `mi.com` | 58 |
| `akamaized.net` | 44 |
| `tiktok.com` | 42 |
| `amazon.com` | 41 |
| `apple.com` | 41 |
| `google.com` | 40 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `epicgames.com` | 22 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `8792504937-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d686t2bj5h7p3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `gr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `dcdhb6nl9plwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1hnmxbg6rp2o6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `hb-targa.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3eub2e21dc6h0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `userid.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `tagging-srv-dpezgegrg6g9e5hq.germanywestcentral-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `aios-otel-collector.g.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `d1lky2ntb9ztpd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1qktnc5zgav32.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `sipok.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `sdkconfig.rus.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d3rm04c4p9a75q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1ke1td7rfeud7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `r3zoen8vxvsr5mygyezm.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `7382031522-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d39szbv30v61dm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d22v2nmahyeg2a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adktracking02-1349985346.eu-west-3.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `conversions-config.reddit.com` | `reddit.com` | subdomain | hagezi_pro_plus |
| `d22exc1qaxxg5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `djaaajcx5ngq4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ilove-asians.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_doh_vpn_bypass |
| `hat.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_doh_vpn_bypass |
| `d3d0wndor0l4xe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `iotanalytics.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `tk.d.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `d3ip4t8fp90x81.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2vl0gdro49u3c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `analytics-gameservices-prod-403338407028.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d183xvcith22ty.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `countly-pf-alb-1209451045.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d5onopbfw009h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vwonwkaqvq-a.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_pro_plus |
| `dns1.nextdns.io` | `nextdns.io` | subdomain | hagezi_doh_vpn_bypass |
| `dezf3o8j9jdt6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d18yyyqht609b0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `tlzqr.datadoghq.com` | `datadoghq.com` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3207
- exact popular domain: 0
- subdomain of popular: 3207
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1984 |
| `amazonaws.com` | 583 |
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
| `d1r27qvpjiaqj3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3tfz9q9zlwk84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2483bverkkvsp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `snowplow-225584898.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `gr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `dcdhb6nl9plwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3qk9u6c2k2cid.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `web-matomo-prd-alb-491040886.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2dpni913sh8cs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2n2qdkjbbe2l7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1zzcae3f37dfx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3mcf0n3hvvfk4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `publicationgroup.substack.com` | `substack.com` | subdomain | hagezi_normal |
| `d1pdf4c3hchi80.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1bioqbsunwnrb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1vg5xiq7qffdj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dsh7ky7308k4b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2dsya5bkwoi1u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dmmzkfd82wayn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mailmunch.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2xxqqn3tj9nf3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1pplo45p828lj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d10fhz7gnk5369.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2cli4kgl5uxre.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `duerzc3hf5let.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `cr.lpx-analytics-p01-central1.bbyus-ana-inspire-p01.ana-inspire-p01.gcp.bestbuy.com` | `bestbuy.com` | subdomain | hagezi_normal |
| `d20nuqz94uw3np.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1hnmxbg6rp2o6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `desgao1zt7irn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3eub2e21dc6h0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d30s0lx1onfwyh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `uconnect-alb-greylabel-1511792371.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2vmavw0uawm2t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `app-analytics-collector-1028745428.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1lky2ntb9ztpd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `sdkconfig.eu.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d318g7p3azvr44.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1mib12jcgwmnv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `de5zarwna0j2q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `sdkconfig.rus.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |

## pro

- Candidates: 4423
- exact popular domain: 2
- subdomain of popular: 4421
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2115 |
| `amazonaws.com` | 938 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 131 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 65 |
| `mi.com` | 58 |
| `googleapis.com` | 49 |
| `akamaized.net` | 43 |
| `tiktok.com` | 42 |
| `amazon.com` | 40 |
| `apple.com` | 39 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 24 |
| `epicgames.com` | 22 |
| `fastly.net` | 20 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `secured-pdf.s3.ca-central-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `d1r27qvpjiaqj3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3tfz9q9zlwk84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2483bverkkvsp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `snowplow-225584898.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `gr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `adx-vpc-winners-1339462696.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `adth-tm-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dcdhb6nl9plwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3qk9u6c2k2cid.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dl-debug.dropbox.com` | `dropbox.com` | subdomain | hagezi_pro_plus |
| `web-matomo-prd-alb-491040886.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2dpni913sh8cs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2n2qdkjbbe2l7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1zzcae3f37dfx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3mcf0n3hvvfk4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `publicationgroup.substack.com` | `substack.com` | subdomain | hagezi_pro_plus |
| `d1pdf4c3hchi80.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `sentry-1690731577.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1bioqbsunwnrb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1vg5xiq7qffdj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `pgteu1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `dsh7ky7308k4b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `firebaselogging.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d2dsya5bkwoi1u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `extranet.ap-south-1.miui-l7-feedback.y5qvxdjy6g.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `dmmzkfd82wayn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `mailmunch.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2xxqqn3tj9nf3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `k8s-sentryk8-sentry-e14f207f7b-2145498619.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2te5kruq0pvbl.cloudfront.net` | `cloudfront.net` | subdomain | shadowwhisperer_malware |
| `d1pplo45p828lj.cloudfront.net` | `cloudfront.net` | subdomain | dandelion_antimalware, hagezi_pro_plus |
| `d10fhz7gnk5369.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2cli4kgl5uxre.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `duerzc3hf5let.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d20nuqz94uw3np.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1hnmxbg6rp2o6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `desgao1zt7irn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `hb-targa.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3eub2e21dc6h0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1067
- exact popular domain: 0
- subdomain of popular: 1067
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `googleapis.com` | 450 |
| `amazonaws.com` | 391 |
| `cloudfront.net` | 179 |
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
| `8792504937-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `sipok.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `be-at-home.s3.ap-northeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `r3zoen8vxvsr5mygyezm.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7382031522-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d16ss8y2j4y0ni.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `bee-apps.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `8942737822-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1133078510-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `qr-r-c72786f9.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `6842441133-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1132038135-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `settlingbucketconfiurationserviceprovider.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `drdjvzvgzo9za.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `u18x5bxrj3rt455fborj.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `1132945666-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7352232859-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d14fz601q37bi4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `6120009538-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8971860005-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `access-authority-66e80f6.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `ln367vs5lj.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d1ismqgtp337lz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `32534a34e6004c3180746df5a4d459ab.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `jxa0xelq0d0xvb5zauoc.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d37zr0io1n6err.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army |
| `vine-reserve-club-bakup-prod.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `8862784759-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `l2cenfdp7flu0nwy17tg.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7492039973-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5252925912-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5512467637-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `gd1kzhjs8gez2pgjccp2.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6391902453-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1h70pym3.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `visualcreates3.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `6772270547-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9930499441-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dhscy6duuv9uf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `1-0-001.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 5926
- exact popular domain: 2
- subdomain of popular: 5924
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2317 |
| `amazonaws.com` | 1512 |
| `googleapis.com` | 555 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 165 |
| `microsoft.com` | 96 |
| `live.com` | 93 |
| `apple.com` | 66 |
| `azure.com` | 65 |
| `mi.com` | 60 |
| `akamaized.net` | 57 |
| `amazon.com` | 48 |
| `google.com` | 48 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `hubspot.com` | 26 |
| `fastly.net` | 25 |
| `reddit.com` | 25 |
| `epicgames.com` | 23 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `8792504937-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `events.c.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `gr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `dcdhb6nl9plwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1lax2pddqj38d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2u9nuq84jlbj2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1hnmxbg6rp2o6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `hb-targa.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3eub2e21dc6h0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `userid.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `tagging-srv-dpezgegrg6g9e5hq.germanywestcentral-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `aios-otel-collector.g.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `d1lky2ntb9ztpd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `finalcut-camera-events.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `sipok.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `sdkconfig.rus.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d3rm04c4p9a75q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `be-at-home.s3.ap-northeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `r3zoen8vxvsr5mygyezm.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7382031522-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d22v2nmahyeg2a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `adktracking02-1349985346.eu-west-3.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `conversions-config.reddit.com` | `reddit.com` | subdomain | hagezi_ultimate |
| `djaaajcx5ngq4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dualstack.mobilelog-815192672.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3d0wndor0l4xe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `iotanalytics.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `tk.d.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `d3ip4t8fp90x81.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2vl0gdro49u3c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `analytics-gameservices-prod-403338407028.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d183xvcith22ty.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `countly-pf-alb-1209451045.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d5onopbfw009h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `vwonwkaqvq-a.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_ultimate |
| `dezf3o8j9jdt6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d18yyyqht609b0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `tlzqr.datadoghq.com` | `datadoghq.com` | subdomain | hagezi_ultimate |
| `webxtsvc.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `d16ss8y2j4y0ni.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |

