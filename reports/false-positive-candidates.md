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

- Candidates: 3801
- exact popular domain: 2
- subdomain of popular: 3799
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1999 |
| `amazonaws.com` | 701 |
| `xiaomi.com` | 210 |
| `microsoft.com` | 98 |
| `live.com` | 86 |
| `azurewebsites.net` | 61 |
| `mi.com` | 58 |
| `samsung.com` | 37 |
| `tiktok.com` | 37 |
| `amazon.com` | 36 |
| `apple.com` | 35 |
| `googleapis.com` | 35 |
| `google.com` | 29 |
| `akamaized.net` | 25 |
| `linkedin.com` | 25 |
| `reddit.com` | 21 |
| `azure.com` | 18 |
| `fastly.net` | 15 |
| `spotify.com` | 13 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2byrpuyl3x3q4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `rnymohjs.telemetry.connect.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d13nu0oomnx5ti.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d21rpkgy8pahcu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `analytics-attribution-va.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro |
| `rog-telemetry-api-dndmh0bge9ggbqeq.canadacentral-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `pgtus6-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `d3rr3d0n31t48m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `venezia-measurements.s3-external-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `analytics-lb-543187732.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `webpublic.substack.com` | `substack.com` | subdomain | hagezi_pro |
| `cdn.fds.api.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `hwa.his.huawei.com` | `huawei.com` | subdomain | hagezi_pro |
| `d1igvjcl1gjs62.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d370pv1i0ks4ah.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1mkq4fbm7j30i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `apiproxy-log-nlb-1f304af4d3ac01a4.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `sdkconfig.rus.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `adserver-1277986481.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2kdl5wcwrtj90.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `tracker-alb-958500657.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `freshatl.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `d1bioqbsunwnrb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2eyuq8th0eqll.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `events.reddit.com` | `reddit.com` | subdomain | hagezi_pro |
| `nw-umwatson.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `admob.google.com` | `google.com` | subdomain | hagezi_pro |
| `daq0d0aotgq0f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `content-analyticsadmin.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `sk.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `dczhbhtz52fpi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `pixel-1891467427.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d27x580xb9ao1l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `du2uh7rq0r0d3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `mon.n.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `ads-useast2a.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro |
| `d2u2lv2h6u18yc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `esc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `package.box.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d3eksfxlf7bv9h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7774
- exact popular domain: 2
- subdomain of popular: 7772
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2581 |
| `amazonaws.com` | 1926 |
| `googleapis.com` | 568 |
| `xiaomi.com` | 272 |
| `azure.com` | 233 |
| `azurewebsites.net` | 186 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 99 |
| `live.com` | 99 |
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
| `appdatas.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `venezia-measurements.s3-external-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `5130123608-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `cdn.fds.api.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `pop-lva1.perf.linkedin.com` | `linkedin.com` | subdomain | onehosts_xtra |
| `performanceparameters.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `du2uh7rq0r0d3.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate |
| `5rjmpws5csezv.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d3q5i0g1zfzd69.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `webview-link.s3-website.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `piwik-bz.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `images.partnersupport.samsung.com` | `samsung.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra |
| `matomo-lb-1189108675.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1i2v9a8xom2hy.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `vn-adtech-prod-us-east-1-backend-creative.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `prod-analytics-api-1407320161.ap-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `cdn-guile.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate, onehosts_xtra, steven_black |
| `d2adxpv8ev13tq.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `d19y03yc9s7c1c.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `prod-metrics-nar-com-1-1072653666.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `snaptu-d.facebook.com` | `facebook.com` | subdomain | onehosts_xtra |
| `counter-mdpr.freetls.fastly.net` | `fastly.net` | subdomain | onehosts_xtra |
| `papercups.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `stats-opencmp-net-1497909053.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `acapros-app.s3-us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `uconnect-alb-greylabel-688203775.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `pagead.google.com` | `google.com` | subdomain | abpvn, adrules_china, anti_ad_china |
| `aan.amazon.com` | `amazon.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra, steven_black, turkish_ad_hosts |
| `wd-prod-cp-eu-north-2-fe.northeurope.cloudapp.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `c3-bgp.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `aax-eu-dub.amazon.com` | `amazon.com` | subdomain | anti_ad_china, peter_lowe, steven_black |
| `d35vb5cccm4xzp.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `dgyrizngtcfck.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d17ndjuagurpsr.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `dh8azcl753e1e.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d1tru86qrby720.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `alfabankua.zendesk.com` | `zendesk.com` | subdomain | hagezi_ultimate |
| `email.teamable.doordash.com` | `doordash.com` | subdomain | onehosts_xtra |
| `cdj-dap.s3-ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | adguard_dns_filter, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1n3g6gayr311x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |

## family

- Candidates: 5883
- exact popular domain: 6
- subdomain of popular: 5877
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2739 |
| `amazonaws.com` | 1173 |
| `googleapis.com` | 496 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 136 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 69 |
| `fastly.net` | 66 |
| `mi.com` | 58 |
| `akamaized.net` | 45 |
| `tiktok.com` | 42 |
| `amazon.com` | 41 |
| `google.com` | 40 |
| `apple.com` | 39 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `hubspot.com` | 18 |
| `epicgames.com` | 14 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d13nu0oomnx5ti.cloudfront.net` | `cloudfront.net` | subdomain | dandelion_antimalware, hagezi_pro_plus, ublock_badware |
| `appdatas.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `analytics-attribution-va.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `venezia-measurements.s3-external-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1b3llzbo1rqxo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `5130123608-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `cdn.fds.api.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `tracker-alb-958500657.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1bioqbsunwnrb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `6783194258-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `performanceparameters.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `adsensehost.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d3cgrdb8z2q375.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `du2uh7rq0r0d3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads-useast2a.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `d2u2lv2h6u18yc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `5rjmpws5csezv.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `d1vp0lv1dmm4hk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `k8s-sentry-sentry-959ccfd368-297275654.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3q5i0g1zfzd69.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `piwik-bz.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `d560g3bzhkqrf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d2oxs0429n9gfd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `images.partnersupport.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `matomo-lb-1189108675.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `video.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d1i2v9a8xom2hy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `vn-adtech-prod-us-east-1-backend-creative.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `5261286564-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d3mr7y154d2qg5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2jgp81mjwggyr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `prod-analytics-api-1407320161.ap-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `cdn-guile.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-us-east-1-cortex.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `gb.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `d19y03yc9s7c1c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d301cxwfymy227.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2a80scaiwzqau.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `prod-metrics-nar-com-1-1072653666.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d18xcs94twaq85.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |

## lite

- Candidates: 3207
- exact popular domain: 0
- subdomain of popular: 3207
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1985 |
| `amazonaws.com` | 579 |
| `xiaomi.com` | 71 |
| `mi.com` | 50 |
| `azurewebsites.net` | 46 |
| `samsung.com` | 40 |
| `microsoft.com` | 36 |
| `tiktok.com` | 36 |
| `newrelic.com` | 20 |
| `akamaized.net` | 19 |
| `apple.com` | 19 |
| `reddit.com` | 19 |
| `amazon.com` | 17 |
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
| `d2byrpuyl3x3q4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d13nu0oomnx5ti.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d21rpkgy8pahcu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `analytics-attribution-va.tiktok.com` | `tiktok.com` | subdomain | hagezi_normal |
| `rog-telemetry-api-dndmh0bge9ggbqeq.canadacentral-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `d3rr3d0n31t48m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `venezia-measurements.s3-external-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `analytics-lb-543187732.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `webpublic.substack.com` | `substack.com` | subdomain | hagezi_normal |
| `cdn.fds.api.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `hwa.his.huawei.com` | `huawei.com` | subdomain | hagezi_normal |
| `d1igvjcl1gjs62.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d370pv1i0ks4ah.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1mkq4fbm7j30i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `apiproxy-log-nlb-1f304af4d3ac01a4.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `sdkconfig.rus.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `adserver-1277986481.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2kdl5wcwrtj90.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `tracker-alb-958500657.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `freshatl.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `d1bioqbsunwnrb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2eyuq8th0eqll.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `events.reddit.com` | `reddit.com` | subdomain | hagezi_normal |
| `daq0d0aotgq0f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dczhbhtz52fpi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d27x580xb9ao1l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `du2uh7rq0r0d3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads-useast2a.tiktok.com` | `tiktok.com` | subdomain | hagezi_normal |
| `d2u2lv2h6u18yc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `package.box.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d3eksfxlf7bv9h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `eu-countly-elb-1457848585.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2dq2ahtl5zl1z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `weather-analytics-events.apple.com` | `apple.com` | subdomain | hagezi_normal |
| `eventcollectorv2-1131000179.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1q7pknmpq2wkm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `app-fnsp-matomo-analytics-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `d2d8qsxiai9qwj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-adtech-beta-us-east-1-ad-quality.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3mzokty951c5w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4464
- exact popular domain: 2
- subdomain of popular: 4462
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2127 |
| `amazonaws.com` | 939 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 128 |
| `microsoft.com` | 120 |
| `live.com` | 89 |
| `azure.com` | 66 |
| `mi.com` | 58 |
| `googleapis.com` | 50 |
| `akamaized.net` | 44 |
| `tiktok.com` | 42 |
| `amazon.com` | 40 |
| `apple.com` | 37 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `fastly.net` | 21 |
| `hubspot.com` | 18 |
| `epicgames.com` | 14 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2byrpuyl3x3q4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d13nu0oomnx5ti.cloudfront.net` | `cloudfront.net` | subdomain | dandelion_antimalware, hagezi_pro_plus |
| `appdatas.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `cybermicto768jubileejhsye6yt6543.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | dandelion_antimalware |
| `d21rpkgy8pahcu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `analytics-attribution-va.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `rog-telemetry-api-dndmh0bge9ggbqeq.canadacentral-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `pgtus6-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `d3rr3d0n31t48m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `venezia-measurements.s3-external-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1b3llzbo1rqxo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `analytics-lb-543187732.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `webpublic.substack.com` | `substack.com` | subdomain | hagezi_pro_plus |
| `cdn.fds.api.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `hwa.his.huawei.com` | `huawei.com` | subdomain | hagezi_pro_plus |
| `d1igvjcl1gjs62.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d370pv1i0ks4ah.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1mkq4fbm7j30i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `apiproxy-log-nlb-1f304af4d3ac01a4.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `sdkconfig.rus.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `adserver-1277986481.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2kdl5wcwrtj90.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `tracker-alb-958500657.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `freshatl.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d1bioqbsunwnrb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2eyuq8th0eqll.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `events.reddit.com` | `reddit.com` | subdomain | hagezi_pro_plus |
| `nw-umwatson.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `admob.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `daq0d0aotgq0f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `performanceparameters.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `zaklkqsdiughwxcuiwiiuqsdqsd.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |
| `content-analyticsadmin.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `sk.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `dczhbhtz52fpi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `pixel-1891467427.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `adsensehost.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d27x580xb9ao1l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `du2uh7rq0r0d3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `mon.n.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 2287
- exact popular domain: 0
- subdomain of popular: 2287
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1402 |
| `googleapis.com` | 446 |
| `amazonaws.com` | 391 |
| `azurewebsites.net` | 17 |
| `substack.com` | 8 |
| `slack.com` | 5 |
| `zendesk.com` | 5 |
| `azure.com` | 4 |
| `tumblr.com` | 2 |
| `akamaized.net` | 1 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `monday.com` | 1 |
| `sentry.io` | 1 |
| `spotify.com` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d13nu0oomnx5ti.cloudfront.net` | `cloudfront.net` | subdomain | dandelion_antimalware, hagezi_tif, ublock_badware |
| `5130123608-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1bioqbsunwnrb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `6783194258-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2u2lv2h6u18yc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d274eq41c39r2n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d2b46e7ax2atfi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d8mrs2p5baql5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d3q5i0g1zfzd69.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `webview-link.s3-website.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2oxs0429n9gfd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1i2v9a8xom2hy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `homologacao-sisp.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5261286564-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2jgp81mjwggyr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d19y03yc9s7c1c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d301cxwfymy227.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2a80scaiwzqau.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `acapros-app.s3-us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d128xibclnq36p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1198dzygjftam.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dk45agakx3yfl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `7382084518-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3rkkddryl936d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dgyrizngtcfck.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dh8azcl753e1e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `5562595389-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d262g11wze3cwd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2fmogbhn5i8qg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1yh10k4hi0fgx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d2g8ksx1za632p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `the-mentor.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d1bf1sb7ks8ojo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d13j11nqjt0s84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2lmura4qilvko.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dp3jryp4.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d3u8vuldqjolr7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `1133104437-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dqv45r33u0ltv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `polandpower.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 6117
- exact popular domain: 2
- subdomain of popular: 6115
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2397 |
| `amazonaws.com` | 1589 |
| `googleapis.com` | 552 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 164 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `azure.com` | 66 |
| `apple.com` | 65 |
| `mi.com` | 60 |
| `akamaized.net` | 58 |
| `google.com` | 48 |
| `amazon.com` | 47 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `fastly.net` | 26 |
| `hubspot.com` | 26 |
| `reddit.com` | 26 |
| `spotify.com` | 22 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d13nu0oomnx5ti.cloudfront.net` | `cloudfront.net` | subdomain | dandelion_antimalware, hagezi_tif, hagezi_ultimate, ublock_badware |
| `appdatas.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `analytics-attribution-va.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate |
| `venezia-measurements.s3-external-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1b3llzbo1rqxo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `5130123608-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `cdn.fds.api.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `tracker-alb-958500657.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1bioqbsunwnrb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `6783194258-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `performanceparameters.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `adsensehost.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `du2uh7rq0r0d3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ads-useast2a.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate |
| `d2u2lv2h6u18yc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d274eq41c39r2n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `5rjmpws5csezv.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `d2b46e7ax2atfi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d8mrs2p5baql5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `k8s-sentry-sentry-959ccfd368-297275654.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3q5i0g1zfzd69.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `webview-link.s3-website.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `piwik-bz.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `d2oxs0429n9gfd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `images.partnersupport.samsung.com` | `samsung.com` | subdomain | hagezi_ultimate |
| `matomo-lb-1189108675.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `video.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `rtb-eu.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate |
| `d1i2v9a8xom2hy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `vn-adtech-prod-us-east-1-backend-creative.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `homologacao-sisp.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5261286564-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `adweek-sales.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3mr7y154d2qg5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2jgp81mjwggyr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `prod-analytics-api-1407320161.ap-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `cdn-guile.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `vn-adtech-beta-us-east-1-cortex.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `gb.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `d19y03yc9s7c1c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |

