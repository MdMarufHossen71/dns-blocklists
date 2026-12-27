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

- Candidates: 3983
- exact popular domain: 2
- subdomain of popular: 3981
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2017 |
| `amazonaws.com` | 887 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 61 |
| `mi.com` | 58 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 36 |
| `amazon.com` | 35 |
| `googleapis.com` | 34 |
| `google.com` | 31 |
| `linkedin.com` | 25 |
| `akamaized.net` | 23 |
| `reddit.com` | 21 |
| `azure.com` | 17 |
| `fastly.net` | 17 |
| `spotify.com` | 14 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `analyticsreporting.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `dkdi62c415jru.cloudfront.net` | `cloudfront.net` | subdomain | phishing_filter |
| `analytics-exp-sg.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro |
| `d318g7p3azvr44.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `pagead.l.google.com` | `google.com` | subdomain | hagezi_pro |
| `tracking.opencandy.com.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `proxy-skadnetwork.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `d22v2nmahyeg2a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d36un5ytqxjgkq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3vvrup2jpfiep.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `o2o.api.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d20kfqepj430zj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `rddiagnostics-g-ch-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `bristol-beacon-assets.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2vvyk8pqw001z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `9h2uawhvxkk0pc.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `amd-athena-rs-install-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `adserver-load-balancer-449180619.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `datatimes.centralus.cloudapp.azure.com` | `azure.com` | subdomain | urlhaus |
| `download-stats.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro |
| `us1-powerpoint-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `dq3yxnlzwhcys.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `lg-bgp-misc.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d1u3772ihhjzwu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d24luoisenoi7j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `vnwjlu7aoh.execute-api.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `later-analytics-reports.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1ev4o49j4zqc3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2cli4kgl5uxre.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1f94w321xtzmt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2qqkq2ozhynzf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `0x00000000000.substack.com` | `substack.com` | subdomain | hagezi_pro |
| `logs.dashlane.com` | `dashlane.com` | subdomain | hagezi_pro |
| `iot-ru-logser.realme.com` | `realme.com` | subdomain | hagezi_pro |
| `prebid-collector-lb-321145981.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `analyticssuitefrontend-pa.clients6.google.com` | `google.com` | subdomain | hagezi_pro |
| `interactive-assets.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3r7h55ola878c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1tjxs5ylo6ah7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1aukpqf83rqhe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7905
- exact popular domain: 2
- subdomain of popular: 7903
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2544 |
| `amazonaws.com` | 2082 |
| `googleapis.com` | 570 |
| `xiaomi.com` | 240 |
| `azure.com` | 235 |
| `azurewebsites.net` | 195 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 102 |
| `live.com` | 99 |
| `akamaized.net` | 83 |
| `google.com` | 76 |
| `amazon.com` | 73 |
| `mi.com` | 72 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `tiktok.com` | 50 |
| `facebook.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `8971696511-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `analytics-exp-sg.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `ub6vh9m8.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `outl00k.netlify.com` | `netlify.com` | subdomain | oisd_big |
| `d2c7xlmseob604.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `rgcore-tracking-us.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `9h2uawhvxkk0pc.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big, urlhaus |
| `amd-athena-rs-install-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `errors-stg01-alb01-1702455688.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dq3yxnlzwhcys.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `d24luoisenoi7j.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `later-analytics-reports.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra, steven_black |
| `prebid-collector-lb-321145981.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `phonesubmissions.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `notice.game.xiaomi.com` | `xiaomi.com` | subdomain | adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `aan.amazon.com` | `amazon.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra, steven_black, turkish_ad_hosts |
| `d1o5qsee7g1r89.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `staging-vivid-data-egress-adwords.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `nifty-tracking-westeu-ext.westeurope.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate |
| `d3tjml0i5ek35w.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `7352886779-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `widgets.itunes.apple.com` | `apple.com` | subdomain | anti_ad_china |
| `d1j818d3wapogd.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d3o8t02ifpvzfo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `geller-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `safe-recover.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, hagezi_ultimate |
| `adeventtracker.spotify.com` | `spotify.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra, steven_black, turkish_ad_hosts |
| `de3hzpms0kfq9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big |
| `qchoh.lg.com` | `lg.com` | subdomain | adguard_dns_filter, adrules_china, onehosts_xtra |
| `g-images.amazon.com` | `amazon.com` | subdomain | onehosts_xtra |
| `apiproxy-logging-s3-2f6e65ada0fecdc5.elb.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d38fey2d93vryi.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adrules_china, hagezi_ultimate, onehosts_xtra |
| `perfops-static.freetls.fastly.net` | `fastly.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `tagging-srv-dpezgegrg6g9e5hq.germanywestcentral-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `faxw2h5zu7ryftrljm2k.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `analytics-prod-load-balancer-836804867.eu-west-3.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `foureyes-adpearance-com-440548151.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `installer.xiaomi.com` | `xiaomi.com` | subdomain | onehosts_xtra |
| `bsp.sasdc.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `laughing-lichterman-cf5866.netlify.com` | `netlify.com` | subdomain | oisd_big |

## family

- Candidates: 6184
- exact popular domain: 6
- subdomain of popular: 6178
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2793 |
| `amazonaws.com` | 1376 |
| `googleapis.com` | 499 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 143 |
| `microsoft.com` | 121 |
| `live.com` | 90 |
| `azure.com` | 71 |
| `fastly.net` | 67 |
| `mi.com` | 59 |
| `amazon.com` | 43 |
| `google.com` | 43 |
| `tiktok.com` | 42 |
| `apple.com` | 41 |
| `akamaized.net` | 38 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `hubspot.com` | 27 |
| `epicgames.com` | 26 |
| `reddit.com` | 26 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `8971696511-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `analytics-exp-sg.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `pagead.l.google.com` | `google.com` | subdomain | hagezi_pro_plus, peter_lowe |
| `analytics-alb-269776019.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2c7xlmseob604.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `7382084518-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d20kfqepj430zj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `rddiagnostics-g-ch-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `rgcore-tracking-us.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d3276n778u4j4k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `9h2uawhvxkk0pc.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `amd-athena-rs-install-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `adserver-load-balancer-449180619.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dq3yxnlzwhcys.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d686t2bj5h7p3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d24luoisenoi7j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `8522573785-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `later-analytics-reports.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1f94w321xtzmt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `iot-ru-logser.realme.com` | `realme.com` | subdomain | hagezi_pro_plus |
| `prebid-collector-lb-321145981.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `analyticssuitefrontend-pa.clients6.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `interactive-assets.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `diodxcszlbmwk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1hl9setcycg81.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_nsfw |
| `d1n0oonh8tma0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d7oskmhnq7sot.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `phonesubmissions.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `d32my1g7y42nkk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `9282005414-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d2s4z2ai7kg189.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `6852324854-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `notice.game.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `aan.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `d1o5qsee7g1r89.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `staging-vivid-data-egress-adwords.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `nifty-tracking-westeu-ext.westeurope.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `d3b4y213ksr6z5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `prod-ace-analytics-fdhfg6gycjfmcmg7.centralus-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d3pkrll6is44dx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3346
- exact popular domain: 0
- subdomain of popular: 3346
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1996 |
| `amazonaws.com` | 654 |
| `xiaomi.com` | 96 |
| `mi.com` | 51 |
| `azurewebsites.net` | 49 |
| `samsung.com` | 40 |
| `microsoft.com` | 35 |
| `tiktok.com` | 35 |
| `apple.com` | 22 |
| `newrelic.com` | 20 |
| `akamaized.net` | 19 |
| `reddit.com` | 19 |
| `amazon.com` | 17 |
| `azure.com` | 16 |
| `fastly.net` | 16 |
| `google.com` | 16 |
| `googleapis.com` | 9 |
| `spotify.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `analytics-exp-sg.tiktok.com` | `tiktok.com` | subdomain | hagezi_normal |
| `d318g7p3azvr44.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `pagead.l.google.com` | `google.com` | subdomain | hagezi_normal |
| `tracking.opencandy.com.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `proxy-skadnetwork.apple.com` | `apple.com` | subdomain | hagezi_normal |
| `d22v2nmahyeg2a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d36un5ytqxjgkq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3vvrup2jpfiep.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `o2o.api.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d20kfqepj430zj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `bristol-beacon-assets.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2vvyk8pqw001z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `amd-athena-rs-install-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `adserver-load-balancer-449180619.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `download-stats.mozilla.org` | `mozilla.org` | subdomain | hagezi_normal |
| `dq3yxnlzwhcys.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1u3772ihhjzwu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d24luoisenoi7j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `later-analytics-reports.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1ev4o49j4zqc3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2cli4kgl5uxre.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1f94w321xtzmt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2qqkq2ozhynzf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `0x00000000000.substack.com` | `substack.com` | subdomain | hagezi_normal |
| `iot-ru-logser.realme.com` | `realme.com` | subdomain | hagezi_normal |
| `prebid-collector-lb-321145981.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `interactive-assets.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3r7h55ola878c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1tjxs5ylo6ah7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1aukpqf83rqhe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `diodxcszlbmwk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dodk8rb03jif9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1n0oonh8tma0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `tr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `d7oskmhnq7sot.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dupcczkfziyd3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d32my1g7y42nkk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1sboz88tkttfp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2a4qm4se0se0m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-adtech-beta-us-east-1-ad-quality.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |

## pro

- Candidates: 4722
- exact popular domain: 2
- subdomain of popular: 4720
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2153 |
| `amazonaws.com` | 1133 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 133 |
| `microsoft.com` | 120 |
| `live.com` | 90 |
| `azure.com` | 68 |
| `mi.com` | 59 |
| `googleapis.com` | 49 |
| `amazon.com` | 42 |
| `tiktok.com` | 42 |
| `google.com` | 40 |
| `apple.com` | 39 |
| `akamaized.net` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `hubspot.com` | 27 |
| `epicgames.com` | 26 |
| `reddit.com` | 25 |
| `fastly.net` | 22 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `dkdi62c415jru.cloudfront.net` | `cloudfront.net` | subdomain | phishing_filter |
| `analytics-exp-sg.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `pagead.l.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `banno-sentry-production.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `analytics-alb-269776019.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2c7xlmseob604.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `tracking.opencandy.com.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d22v2nmahyeg2a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d20kfqepj430zj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `rddiagnostics-g-ch-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d2vvyk8pqw001z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `rgcore-tracking-us.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `rum.af-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `9h2uawhvxkk0pc.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `amd-athena-rs-install-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `adserver-load-balancer-449180619.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `download-stats.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro_plus |
| `dq3yxnlzwhcys.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d24luoisenoi7j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `later-analytics-reports.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1ev4o49j4zqc3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2cli4kgl5uxre.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1f94w321xtzmt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `0x00000000000.substack.com` | `substack.com` | subdomain | hagezi_pro_plus |
| `logs.dashlane.com` | `dashlane.com` | subdomain | hagezi_pro_plus |
| `iot-ru-logser.realme.com` | `realme.com` | subdomain | hagezi_pro_plus |
| `prebid-collector-lb-321145981.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `analyticssuitefrontend-pa.clients6.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `interactive-assets.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `diodxcszlbmwk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1n0oonh8tma0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d7oskmhnq7sot.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `phonesubmissions.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `d32my1g7y42nkk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `devicebind.ebay.com` | `ebay.com` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-us-east-1-ad-quality.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `notice.game.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d3q762vmkbqrah.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `aan.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `d1o5qsee7g1r89.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1197
- exact popular domain: 0
- subdomain of popular: 1197
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `amazonaws.com` | 513 |
| `googleapis.com` | 449 |
| `cloudfront.net` | 188 |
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
| `8971696511-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ub6vh9m8.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `7382084518-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9h2uawhvxkk0pc.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `8522573785-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9282005414-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6852324854-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7352886779-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `waws-prod-blu-247-e7b3.eastus.cloudapp.azure.com` | `azure.com` | subdomain | stalkerware |
| `d3o8t02ifpvzfo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `gtdsgjewouewshdgywbzbdsje.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `safe-recover.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `faxw2h5zu7ryftrljm2k.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `4hf34dkvmvmp99pzrdlo48d75r67sk.s3.eu-south-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5691854321-miejsca.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8621597056-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `newsamericans89.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |
| `npc2txsxp23zyii.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `5372585531-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3uexwarxkd1ug.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d14fz601q37bi4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `1132837296-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `mojouarua.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `5222837149-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7b06c9ayc75lbhns.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `5262297624-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1181411769-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7382115928-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `86luzljunqtxp7vp.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `28fm8cz3umsd.s3.eu-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `on8okjjom56cgjzj.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `intra-frostbank-web-staging.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army, phishing_filter |
| `c126t4lxjuevjhqd.s3.eu-south-2.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `7722292464-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `mtebjyeqy6ukv.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `6151815281-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `cloudspechierde.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `7361726785-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8862768766-miejsca.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9gtkxvu5j0vv6lxy.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |

## ultimate

- Candidates: 6237
- exact popular domain: 2
- subdomain of popular: 6235
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2352 |
| `amazonaws.com` | 1747 |
| `googleapis.com` | 554 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 170 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 68 |
| `azure.com` | 68 |
| `mi.com` | 61 |
| `akamaized.net` | 52 |
| `amazon.com` | 50 |
| `google.com` | 49 |
| `linkedin.com` | 47 |
| `tiktok.com` | 45 |
| `samsung.com` | 37 |
| `hubspot.com` | 29 |
| `epicgames.com` | 28 |
| `fastly.net` | 26 |
| `reddit.com` | 26 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `8971696511-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `analytics-exp-sg.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate |
| `ub6vh9m8.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `pagead.l.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `analytics-alb-269776019.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2c7xlmseob604.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `7382084518-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d20kfqepj430zj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `rddiagnostics-g-ch-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `rgcore-tracking-us.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `9h2uawhvxkk0pc.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `amd-athena-rs-install-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `adserver-load-balancer-449180619.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `errors-stg01-alb01-1702455688.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dq3yxnlzwhcys.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d24luoisenoi7j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `8522573785-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `later-analytics-reports.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1f94w321xtzmt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `iot-ru-logser.realme.com` | `realme.com` | subdomain | hagezi_ultimate |
| `prebid-collector-lb-321145981.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `analyticssuitefrontend-pa.clients6.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `interactive-assets.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `diodxcszlbmwk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1n0oonh8tma0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d7oskmhnq7sot.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `phonesubmissions.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `d32my1g7y42nkk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `9282005414-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6852324854-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `notice.game.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `aan.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `d1o5qsee7g1r89.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `staging-vivid-data-egress-adwords.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `nifty-tracking-westeu-ext.westeurope.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate |
| `prod-ace-analytics-fdhfg6gycjfmcmg7.centralus-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d3pkrll6is44dx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `audiencelab-sdk-backend-1051822917.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `analytic-lepro-lb-eu-01-2137013281.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d37xvfvxl95pq8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |

