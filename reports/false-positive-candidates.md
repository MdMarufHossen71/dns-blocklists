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

- Candidates: 3807
- exact popular domain: 2
- subdomain of popular: 3805
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2000 |
| `amazonaws.com` | 702 |
| `xiaomi.com` | 210 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 62 |
| `mi.com` | 58 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `amazon.com` | 36 |
| `tiktok.com` | 36 |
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
| `d227cncaprzd7y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `supportrecover.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `tr6.snapchat.com` | `snapchat.com` | subdomain | hagezi_pro |
| `d2nje72ms8ylvb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `gstat.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `usc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `d2fbkzyicji7c4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dw9uc6c6b8nwx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1ol7fsyj96wwo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1jnvfp2m6fzvq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `vn-adtech-admanager-db-instance-2.cdo9fyzas3fk.us-east-1.rds.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d31qbv1cthcecs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `tgtus1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `rum.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `de.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `analytics.atlassian.com` | `atlassian.com` | subdomain | hagezi_pro |
| `d3ept9mddcbuhi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `37be4d7f4c7b5e.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `d1fs2ef81chg3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `rddiagnostics-g-in-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `d19xf4taj229i8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `gb.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `d3x0jb14w6nqz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1i76h1c9mme1m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dp94m8xzwqsjk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `pwobfhfg.telemetry.connect.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d7016uqa4s0lw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `desgao1zt7irn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `images.it.business.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `dfck9uqiatqhh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3ahinqqx1dy5v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dualstack.splunk-collector-73431122.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `ads-api.x.com` | `x.com` | subdomain | hagezi_pro |
| `adtrack-php-loadbalancer-vpc-1246401395.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2i4wzwe8j1np9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dr6vcclmzwk74.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `notifications.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `d3p27nzp3rc51k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `da5h676k6d22w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dsh7ky7308k4b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7735
- exact popular domain: 2
- subdomain of popular: 7733
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2540 |
| `amazonaws.com` | 1920 |
| `googleapis.com` | 569 |
| `xiaomi.com` | 272 |
| `azure.com` | 232 |
| `azurewebsites.net` | 187 |
| `microsoft.com` | 177 |
| `windows.com` | 120 |
| `apple.com` | 100 |
| `live.com` | 99 |
| `akamaized.net` | 90 |
| `google.com` | 76 |
| `mi.com` | 71 |
| `amazon.com` | 70 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `bin5y4muil.execute-api.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra, steven_black |
| `tracking.ibm.uber.com` | `uber.com` | subdomain | hagezi_ultimate |
| `cbn14prdapp01-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `d31qbv1cthcecs.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adrules_china, hagezi_ultimate, onehosts_xtra, turk_adlist, turkish_ad_hosts |
| `tgtus1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `d3x0jb14w6nqz.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `dp94m8xzwqsjk.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `pdforte.s3.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra, shadowwhisperer_malware |
| `d2i4wzwe8j1np9.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `zoommail-tracking.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `5213963877-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `notifications.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate, phishing_army |
| `d3p27nzp3rc51k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `anq3jmd5jt4tw7aa5xj6.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `d1n00d49gkbray.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra |
| `talkback-public.mozilla.org` | `mozilla.org` | subdomain | hagezi_ultimate |
| `uhu53735.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `str2-fsca-track.bestbuy.com` | `bestbuy.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, onehosts_xtra |
| `d173vboxjdq5zh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `metrics.ol.epicgames.com` | `epicgames.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `events.shopify.com` | `shopify.com` | subdomain | hagezi_ultimate |
| `ddacn6pr5v0tl.cloudfront.net` | `cloudfront.net` | subdomain | adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `staging.rollback.log.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `prd-dvc-pod1-telemetry-alb-podlb-1839613386.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `iadsdk.apple.com` | `apple.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, awavenue, filterslist_ko, hagezi_ultimate, oisd_big, onehosts_xtra, steven_black, turk_adlist |
| `bn4sch101121709.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `nfl-player-metrics.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d20qwf0wrdtevy.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `k8s-sentry-sentryng-d1c2f382ab-469c34471d99b548.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `matomo-dusk-prod-alb-2018021303.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `app-gtmtagging-tagging.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d1r27qvpjiaqj3.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d3clybje3sun07.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ads-staging.pinterest.com` | `pinterest.com` | subdomain | onehosts_xtra |
| `client-log-forwarder.1password.com` | `1password.com` | subdomain | hagezi_ultimate |
| `daisy.ubuntu.com` | `ubuntu.com` | subdomain | hagezi_ultimate |
| `device-metrics-us.amazon.com` | `amazon.com` | subdomain | abpvn, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra, steven_black, turkish_ad_hosts |
| `d2k7gvkt8o1fo8.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `gtm-sst-external-production-alb-933915895.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `by1prdapp02-canary.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |

## family

- Candidates: 5898
- exact popular domain: 6
- subdomain of popular: 5892
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2742 |
| `amazonaws.com` | 1175 |
| `googleapis.com` | 497 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 136 |
| `microsoft.com` | 122 |
| `live.com` | 89 |
| `azure.com` | 68 |
| `fastly.net` | 65 |
| `mi.com` | 58 |
| `akamaized.net` | 47 |
| `amazon.com` | 42 |
| `tiktok.com` | 42 |
| `apple.com` | 41 |
| `google.com` | 40 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `epicgames.com` | 20 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d227cncaprzd7y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `tr6.snapchat.com` | `snapchat.com` | subdomain | hagezi_pro_plus |
| `d36eci12znttta.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d31qbv1cthcecs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `tgtus1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `collector-proxy-alb-1422516912.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3x0jb14w6nqz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1i76h1c9mme1m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `dp94m8xzwqsjk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `pdforte.s3.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |
| `images.it.business.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `d3uym7n1flvv1x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d2i4wzwe8j1np9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `5213963877-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `dr6vcclmzwk74.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `notifications.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus, phishing_army |
| `d3p27nzp3rc51k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `anq3jmd5jt4tw7aa5xj6.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `a.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d1n00d49gkbray.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `keha-matomo-tmt-qa-qa.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `talkback-public.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro_plus |
| `t7.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `dg0hrtzcus4q4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2zbrsgwxpxcye.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `analytics-alv.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `uhu53735.s3.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `d173vboxjdq5zh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `metrics.ol.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus |
| `fn-b2-prd-analytics-app.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `k8s-analytic-ingestio-43aa119292-1104875533.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d10nkw6w2k1o10.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `adn.ebay.com` | `ebay.com` | subdomain | hagezi_pro_plus |
| `ddacn6pr5v0tl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d10lpgp6xz60nq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1mib12jcgwmnv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dzcx04lyk9hjp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `prd-dvc-pod1-telemetry-alb-podlb-1839613386.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3hnq31zdoi8ks.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d15kdaxu5c0hfw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3215
- exact popular domain: 0
- subdomain of popular: 3215
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1987 |
| `amazonaws.com` | 583 |
| `xiaomi.com` | 72 |
| `mi.com` | 49 |
| `azurewebsites.net` | 47 |
| `samsung.com` | 40 |
| `microsoft.com` | 36 |
| `tiktok.com` | 35 |
| `apple.com` | 21 |
| `newrelic.com` | 20 |
| `akamaized.net` | 19 |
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
| `d227cncaprzd7y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `supportrecover.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `tr6.snapchat.com` | `snapchat.com` | subdomain | hagezi_normal |
| `d2nje72ms8ylvb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2fbkzyicji7c4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dw9uc6c6b8nwx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1ol7fsyj96wwo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1jnvfp2m6fzvq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-adtech-admanager-db-instance-2.cdo9fyzas3fk.us-east-1.rds.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d31qbv1cthcecs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `rum.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `analytics.atlassian.com` | `atlassian.com` | subdomain | hagezi_normal |
| `d3ept9mddcbuhi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1fs2ef81chg3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `rddiagnostics-g-in-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `d19xf4taj229i8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `gb.tv.global.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `d3x0jb14w6nqz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1i76h1c9mme1m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dp94m8xzwqsjk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d7016uqa4s0lw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `smetrics.mastercard.com` | `mastercard.com` | subdomain | hagezi_normal |
| `desgao1zt7irn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `images.it.business.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `dfck9uqiatqhh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3ahinqqx1dy5v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dualstack.splunk-collector-73431122.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `ads-api.x.com` | `x.com` | subdomain | hagezi_normal |
| `d2i4wzwe8j1np9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dr6vcclmzwk74.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3p27nzp3rc51k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `da5h676k6d22w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dsh7ky7308k4b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mobiletelemetry.ebay.com` | `ebay.com` | subdomain | hagezi_normal |
| `d1diqetif5itzx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `a.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `beacon.dropbox.com` | `dropbox.com` | subdomain | hagezi_normal |
| `d2ry9vue95px0b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2jgbcah46jjed.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1n00d49gkbray.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4472
- exact popular domain: 2
- subdomain of popular: 4470
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2127 |
| `amazonaws.com` | 940 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 127 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 65 |
| `mi.com` | 58 |
| `googleapis.com` | 50 |
| `akamaized.net` | 46 |
| `tiktok.com` | 42 |
| `amazon.com` | 41 |
| `apple.com` | 39 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `epicgames.com` | 20 |
| `fastly.net` | 20 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d227cncaprzd7y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `supportrecover.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `tr6.snapchat.com` | `snapchat.com` | subdomain | hagezi_pro_plus |
| `d2nje72ms8ylvb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `otel-gateway-alb-1435683577.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `gstat.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `bc-adx-config-prod-101642568.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1g145x70srn7h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `usc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `d2fbkzyicji7c4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `dw9uc6c6b8nwx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1ol7fsyj96wwo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1jnvfp2m6fzvq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `vn-adtech-admanager-db-instance-2.cdo9fyzas3fk.us-east-1.rds.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d31qbv1cthcecs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `chromecontentsuggestions-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `tgtus1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `rum.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `de.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `analytics.atlassian.com` | `atlassian.com` | subdomain | hagezi_pro_plus |
| `collector-proxy-alb-1422516912.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3ept9mddcbuhi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `37be4d7f4c7b5e.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `d1fs2ef81chg3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `rddiagnostics-g-in-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d19xf4taj229i8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `gb.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `d3x0jb14w6nqz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1i76h1c9mme1m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `forums-sonarr-tv.s3.dualstack.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dp94m8xzwqsjk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `pdforte.s3.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |
| `d7016uqa4s0lw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `desgao1zt7irn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `images.it.business.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `dfck9uqiatqhh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3ahinqqx1dy5v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `dualstack.splunk-collector-73431122.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ads-api.x.com` | `x.com` | subdomain | hagezi_pro_plus |
| `adtrack-php-loadbalancer-vpc-1246401395.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 2213
- exact popular domain: 0
- subdomain of popular: 2213
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1334 |
| `googleapis.com` | 447 |
| `amazonaws.com` | 384 |
| `azurewebsites.net` | 18 |
| `substack.com` | 8 |
| `zendesk.com` | 6 |
| `slack.com` | 5 |
| `azure.com` | 4 |
| `tumblr.com` | 2 |
| `akamaized.net` | 1 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `sentry.io` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d227cncaprzd7y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3x0jb14w6nqz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1i76h1c9mme1m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dp94m8xzwqsjk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `pdforte.s3.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |
| `corphostedfileservices.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2i4wzwe8j1np9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `5213963877-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `notifications.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d3p27nzp3rc51k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `anq3jmd5jt4tw7aa5xj6.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dg0hrtzcus4q4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `uhu53735.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d10nkw6w2k1o10.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dzcx04lyk9hjp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `5030019975-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6912544046-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5130123608-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2zrhnhjlfcuhf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `bbxq-ve64ntjaah2r1ec.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d2k7gvkt8o1fo8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d262g11wze3cwd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `email-verlification-notice-129188-6f60cdda.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `b5cc0a43nky31m5n306h.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `mplab-metrics.s3-website-us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d1ukp4rdr0i4nl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dgaf2ncy4dtan.cloudfront.net` | `cloudfront.net` | subdomain | shadowwhisperer_malware |
| `d3ixcffzcz1zze.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `d14zhsq5aop7ap.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3i1asoswufp5k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `blooming.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d1h2plpxnhapt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1n7ypf85zfej7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3cesrg5igdcgt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1jum8517nhtf1.cloudfront.net` | `cloudfront.net` | subdomain | shadowwhisperer_malware |
| `d24g87zbxr4yiz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1852uckuj7o1j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2oy22m6xey08r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2rx475ezvxy0h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d10fhz7gnk5369.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |

## ultimate

- Candidates: 6061
- exact popular domain: 2
- subdomain of popular: 6059
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2348 |
| `amazonaws.com` | 1580 |
| `googleapis.com` | 553 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 161 |
| `microsoft.com` | 96 |
| `live.com` | 93 |
| `apple.com` | 66 |
| `azure.com` | 65 |
| `akamaized.net` | 60 |
| `mi.com` | 60 |
| `amazon.com` | 48 |
| `google.com` | 48 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `hubspot.com` | 26 |
| `reddit.com` | 26 |
| `fastly.net` | 25 |
| `epicgames.com` | 21 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d227cncaprzd7y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `tr6.snapchat.com` | `snapchat.com` | subdomain | hagezi_ultimate |
| `tracking.ibm.uber.com` | `uber.com` | subdomain | hagezi_ultimate |
| `d31qbv1cthcecs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `tgtus1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `collector-proxy-alb-1422516912.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3x0jb14w6nqz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d1i76h1c9mme1m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `dp94m8xzwqsjk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `pdforte.s3.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |
| `adweek-sales.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `images.it.business.samsung.com` | `samsung.com` | subdomain | hagezi_ultimate |
| `corphostedfileservices.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2i4wzwe8j1np9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `zoommail-tracking.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `5213963877-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dr6vcclmzwk74.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `notifications.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate, phishing_army |
| `d3p27nzp3rc51k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `anq3jmd5jt4tw7aa5xj6.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `a.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d1n00d49gkbray.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `keha-matomo-tmt-qa-qa.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `talkback-public.mozilla.org` | `mozilla.org` | subdomain | hagezi_ultimate |
| `t7.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `dg0hrtzcus4q4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d2zbrsgwxpxcye.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `analytics-alv.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `uhu53735.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d173vboxjdq5zh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `metrics.ol.epicgames.com` | `epicgames.com` | subdomain | hagezi_ultimate |
| `fn-b2-prd-analytics-app.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `k8s-analytic-ingestio-43aa119292-1104875533.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d10nkw6w2k1o10.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `adn.ebay.com` | `ebay.com` | subdomain | hagezi_ultimate |
| `events.shopify.com` | `shopify.com` | subdomain | hagezi_ultimate |
| `ddacn6pr5v0tl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d10lpgp6xz60nq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1mib12jcgwmnv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `staging.rollback.log.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |

