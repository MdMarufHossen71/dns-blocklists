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

- Candidates: 3803
- exact popular domain: 2
- subdomain of popular: 3801
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2000 |
| `amazonaws.com` | 732 |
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
| `pk.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `d2a4qm4se0se0m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ad-interactions-prod-lb-773417274.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `advertising-api.amazon.com` | `amazon.com` | subdomain | hagezi_pro |
| `d1rkd1d0jv6skn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1kfcch39h5g0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d362plazjjo29c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dgu9g3a2kzqx2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `info.redhat.com` | `redhat.com` | subdomain | hagezi_pro |
| `w35-reporting-nel.reddit.com` | `reddit.com` | subdomain | hagezi_pro |
| `d1snv67wdds0p2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d235m8fpdlskx9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3flai6f7brtcx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `observe.gitlab.com` | `gitlab.com` | subdomain | hagezi_pro |
| `muon-collector-kube-1510719261.ca-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `djvby0s5wa7p7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1pwvobm9k031m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d94qwxh6czci4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `crashlytics.twitter.com` | `twitter.com` | subdomain | hagezi_pro |
| `matomo-wpmudev-analytics1-925643958.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `zreality-matomo-alb-613001580.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1bioqbsunwnrb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d37l98t2r94go6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `usage-analytics-prod-use1-1514166087.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d23a1izvegnhq4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `rddiagnostics-g-es-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `wetracker.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `d1a3jb5hjny5s4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1uwd25yvxu96k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `mcs.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro |
| `matomo-lb-1420184415.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `drm.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `dmdigbrzjbmso.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `rddiagnostics-g-apac-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `iam-rum-intake.datadoghq.com` | `datadoghq.com` | subdomain | hagezi_pro |
| `d2kd9y1bp4zc6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1kvy51zounghe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `mob.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d49z64r3ud4kq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1j1m9awq6n3x3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7640
- exact popular domain: 2
- subdomain of popular: 7638
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2528 |
| `amazonaws.com` | 1875 |
| `googleapis.com` | 570 |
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
| `advertising-api.amazon.com` | `amazon.com` | subdomain | adrules_china, hagezi_ultimate, onehosts_xtra |
| `d362plazjjo29c.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `crashlytics.twitter.com` | `twitter.com` | subdomain | hagezi_ultimate |
| `matomo-wpmudev-analytics1-925643958.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `amd-athena-rs-install-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big, onehosts_xtra |
| `d2kd9y1bp4zc6.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d246saqh390j7c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dcfp34qvpnvzf.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `dpjf9a2rbjbvp.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d3sh7inoi83mn7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d3t87ooo0697p8.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra, turkish_ad_hosts |
| `d325guje460pxh.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `d2sucq8qh4zqzj.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `tgtus1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `d27qdop2sa027t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `sensors-pro-analytics-nlbtoalb-1031ce3406151b89.elb.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d1jnvfp2m6fzvq.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `experimental-api.asm.skype.com` | `skype.com` | subdomain | onehosts_xtra |
| `q2thwmniiab-xsc4mrav.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `fafafa1s.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `mobile.events.data.microsoft.com` | `microsoft.com` | subdomain | awavenue, turkish_ad_hosts |
| `informer-cdn2.monday.com` | `monday.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `playmoviesdfe-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `8732950194-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `wl.spotify.com` | `spotify.com` | subdomain | peter_lowe, steven_black |
| `8522399666-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dz6uw9vrm7nx6.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d1kzm6rtbvkdln.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `6772270547-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6572894473-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `sgtus1-excel-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `dcbbwymp1bhlf.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `9930541982-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `metrics-config.icloud.com` | `icloud.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `euc-powerpoint-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `instantmessaging-pa.clients6.google.com` | `google.com` | subdomain | onehosts_xtra |
| `d2dyjetg3tc2wn.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `dgkytklfjrqkb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `alb-sentry-https-1498065473.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `pixelmator-events.infoapps.apple.com` | `apple.com` | subdomain | hagezi_ultimate |

## family

- Candidates: 5880
- exact popular domain: 6
- subdomain of popular: 5874
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2728 |
| `amazonaws.com` | 1208 |
| `googleapis.com` | 498 |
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
| `advertising-api.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `d362plazjjo29c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `tor.eff.org` | `eff.org` | subdomain | hagezi_doh_vpn_bypass |
| `d94qwxh6czci4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `crashlytics.twitter.com` | `twitter.com` | subdomain | hagezi_pro_plus |
| `matomo-wpmudev-analytics1-925643958.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `rddiagnostics-g-es-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `matomo-lb-1420184415.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `drm.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `rddiagnostics-g-apac-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d2kd9y1bp4zc6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `mob.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `dpjf9a2rbjbvp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vn-pdn-prod-us-east-1-media-metrics.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3sh7inoi83mn7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3t87ooo0697p8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2sucq8qh4zqzj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `logs.appsource.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `tgtus1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `clarity-ingest-eus-c-sc.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `sensors-pro-analytics-nlbtoalb-1031ce3406151b89.elb.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `errors-prd01-alb01-181037707.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `vn-adtech-prod-us-east-1-frontend.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `defppmasu35cw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1o29kof4patkc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d1jnvfp2m6fzvq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3gi6isrskhoq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `6762330791-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d3atjwc1bjssrv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `q2thwmniiab-xsc4mrav.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `ad-interactions-prod-lb-484900216.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d37sevptuztre3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3t5ngjixpjdho.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2pxbld8wrqyrk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d15zz1wnshx5hy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d2plvr06eh7yf2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `mobile.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `1132789769-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `dxz454z33ibrc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `8732950194-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |

## lite

- Candidates: 3209
- exact popular domain: 0
- subdomain of popular: 3209
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1983 |
| `amazonaws.com` | 585 |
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
| `d2a4qm4se0se0m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ad-interactions-prod-lb-773417274.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1rkd1d0jv6skn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1kfcch39h5g0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d362plazjjo29c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dgu9g3a2kzqx2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `w35-reporting-nel.reddit.com` | `reddit.com` | subdomain | hagezi_normal |
| `d1snv67wdds0p2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d235m8fpdlskx9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3flai6f7brtcx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `muon-collector-kube-1510719261.ca-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `djvby0s5wa7p7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1pwvobm9k031m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d94qwxh6czci4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `matomo-wpmudev-analytics1-925643958.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `zreality-matomo-alb-613001580.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1bioqbsunwnrb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d37l98t2r94go6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `usage-analytics-prod-use1-1514166087.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d23a1izvegnhq4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `rddiagnostics-g-es-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `wetracker.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `d1a3jb5hjny5s4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1uwd25yvxu96k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mcs.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_normal |
| `matomo-lb-1420184415.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dmdigbrzjbmso.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `rddiagnostics-g-apac-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `iam-rum-intake.datadoghq.com` | `datadoghq.com` | subdomain | hagezi_normal |
| `d2kd9y1bp4zc6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1kvy51zounghe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d49z64r3ud4kq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1j1m9awq6n3x3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `teamproject.substack.com` | `substack.com` | subdomain | hagezi_normal |
| `dpjf9a2rbjbvp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-pdn-prod-us-east-1-media-metrics.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `do69ll745l27z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dc5k8fg5ioc8s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3evio1yid77jr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3t87ooo0697p8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4446
- exact popular domain: 2
- subdomain of popular: 4444
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2114 |
| `amazonaws.com` | 965 |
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
| `vmss-clarity-ingest-eus2-g.eastus2.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `sas-ads-v3-load-balancer-576131235.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `pk.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `d2a4qm4se0se0m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ad-interactions-prod-lb-773417274.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `advertising-api.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `d1rkd1d0jv6skn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads2-asp-404559882.ap-northeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1kfcch39h5g0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d362plazjjo29c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dgu9g3a2kzqx2.cloudfront.net` | `cloudfront.net` | subdomain | dandelion_antimalware, hagezi_pro_plus |
| `rvrc-gtm-tagging-production.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `info.redhat.com` | `redhat.com` | subdomain | hagezi_pro_plus |
| `w35-reporting-nel.reddit.com` | `reddit.com` | subdomain | hagezi_pro_plus |
| `d1snv67wdds0p2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `sgtm-erlingchristensen-tagging-server.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d235m8fpdlskx9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3flai6f7brtcx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `observe.gitlab.com` | `gitlab.com` | subdomain | hagezi_pro_plus |
| `muon-collector-kube-1510719261.ca-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `djvby0s5wa7p7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1pwvobm9k031m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d94qwxh6czci4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `crashlytics.twitter.com` | `twitter.com` | subdomain | hagezi_pro_plus |
| `matomo-wpmudev-analytics1-925643958.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `zreality-matomo-alb-613001580.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1bioqbsunwnrb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d37l98t2r94go6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `usage-analytics-prod-use1-1514166087.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d23a1izvegnhq4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d11tldh9zr4z08.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `rddiagnostics-g-es-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `wetracker.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d1a3jb5hjny5s4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1uwd25yvxu96k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `mcs.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `matomo-lb-1420184415.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `drm.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `dmdigbrzjbmso.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `obe-analytics-svc.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1092
- exact popular domain: 0
- subdomain of popular: 1092
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `googleapis.com` | 449 |
| `amazonaws.com` | 413 |
| `cloudfront.net` | 183 |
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
| `d246saqh390j7c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d27qdop2sa027t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `6762330791-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `q2thwmniiab-xsc4mrav.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `fafafa1s.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `1132789769-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8732950194-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8522399666-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dz6uw9vrm7nx6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `6772270547-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6572894473-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1133104437-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9930541982-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dpdlwahh-z9eg4kva.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `dgkytklfjrqkb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `5521648284-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `steelseries.zendesk.com` | `zendesk.com` | subdomain | urlhaus |
| `d39xdw70idetkz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `cloudsupport5.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `6772514073-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `faxw2h5zu7ryftrljm2k.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6881221536-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `be-at-home.s3.ap-northeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `6852341108-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `imnotproudof.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `anwim.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army |
| `d37zr0io1n6err.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army |
| `8911600128-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `e24892610.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `7393986638-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2f4zpg1mgzwov.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `5342204748-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `xk-tundra-tamp-rowan-547e43d1.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `glucopril.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `6391902453-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `tfsg789psuhrggbpk167.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `nhdata.s3-us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `9452179284-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `sdfszvcz23dszc.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d3c4w812zqrvlw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |

## ultimate

- Candidates: 5950
- exact popular domain: 2
- subdomain of popular: 5948
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2322 |
| `amazonaws.com` | 1534 |
| `googleapis.com` | 554 |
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
| `advertising-api.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `d362plazjjo29c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d94qwxh6czci4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `crashlytics.twitter.com` | `twitter.com` | subdomain | hagezi_ultimate |
| `matomo-wpmudev-analytics1-925643958.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `rddiagnostics-g-es-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `events.apps.grafana.com` | `grafana.com` | subdomain | hagezi_ultimate |
| `matomo-lb-1420184415.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `drm.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `rddiagnostics-g-apac-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `d2kd9y1bp4zc6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d246saqh390j7c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `mob.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `dpjf9a2rbjbvp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `vn-pdn-prod-us-east-1-media-metrics.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3sh7inoi83mn7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3t87ooo0697p8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2sucq8qh4zqzj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `logs.appsource.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `tgtus1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `d27qdop2sa027t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `clarity-ingest-eus-c-sc.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate |
| `sensors-pro-analytics-nlbtoalb-1031ce3406151b89.elb.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `errors-prd01-alb01-181037707.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `vn-adtech-prod-us-east-1-frontend.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `defppmasu35cw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1jnvfp2m6fzvq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3gi6isrskhoq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1liekpayvooaz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `6762330791-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `q2thwmniiab-xsc4mrav.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `ad-interactions-prod-lb-484900216.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d37sevptuztre3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3t5ngjixpjdho.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2pxbld8wrqyrk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `fafafa1s.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `informer-cdn2.monday.com` | `monday.com` | subdomain | hagezi_ultimate |
| `1132789769-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dxz454z33ibrc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `playmoviesdfe-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |

