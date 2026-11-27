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

- Candidates: 3894
- exact popular domain: 2
- subdomain of popular: 3892
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2001 |
| `amazonaws.com` | 756 |
| `xiaomi.com` | 210 |
| `microsoft.com` | 98 |
| `live.com` | 84 |
| `azurewebsites.net` | 59 |
| `mi.com` | 58 |
| `akamaized.net` | 37 |
| `samsung.com` | 37 |
| `amazon.com` | 36 |
| `tiktok.com` | 36 |
| `apple.com` | 35 |
| `googleapis.com` | 35 |
| `google.com` | 29 |
| `linkedin.com` | 26 |
| `netflix.com` | 22 |
| `reddit.com` | 21 |
| `azure.com` | 18 |
| `fastly.net` | 17 |
| `datadoghq.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d169bbxks24g2u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `sp-prod-collector-lb-8027305.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `crashlyticsreports-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `d3nz96k4xfpkvu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ads.youtube.com` | `youtube.com` | subdomain | hagezi_pro |
| `d1bf1sb7ks8ojo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `appsflyer-events.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro |
| `d2v02itv0y9u9t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2ers4gi7coxau.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `rum16.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro |
| `ads.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `w40-reporting.reddit.com` | `reddit.com` | subdomain | hagezi_pro |
| `pgtus5-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `du8783wkf05yr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ad-stage-356375666.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `zitcha-snowplow.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2trpg4l6gqit0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `pgtca1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `d2nq0f8d9ofdwv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2w9cdu84xc4eq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `telem-edge.smartscreen.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `noc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `d1cg2aopojxanm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1om9znyumzhxf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d15gt9gwxw5wu0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1voskqidohxxs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `misc.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d18hqfm1ev805k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d39yds8oe4n4jq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `7q1z79gxsi.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_pro |
| `d1yyhdmsmo3k5p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dh5rg5aebo6yx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `appstore.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `snowplowprdnlb-1490493263.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `adserver-part-794439753.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3c0hjeoqmryl5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `analytics-elb-12538257.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2tvgfsghnrkwb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2j74sjmqqyf26.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1kttpj1t6674w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 8625
- exact popular domain: 2
- subdomain of popular: 8623
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 3153 |
| `amazonaws.com` | 2013 |
| `googleapis.com` | 565 |
| `xiaomi.com` | 272 |
| `azure.com` | 235 |
| `azurewebsites.net` | 193 |
| `microsoft.com` | 178 |
| `epicgames.com` | 155 |
| `windows.com` | 120 |
| `apple.com` | 101 |
| `live.com` | 99 |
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
| `pgtus5-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `d2nq0f8d9ofdwv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `cda-foundations.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5372585531-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d1voskqidohxxs.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `misc.pandora.xiaomi.com` | `xiaomi.com` | subdomain | anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `drqizq79acwb026xmwjv.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `d31o2k8hutiibd.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `dq06u9lt5akr2.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `bot-detection-function-app.azurewebsites.net` | `azurewebsites.net` | subdomain | onehosts_xtra |
| `d2nz8k4xyoudsx.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `holdings-412-wp.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big, phishing_army, phishing_filter |
| `alb-matomo-vls-1559573071.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1i3h541wbnrfi.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `analytics2-meride-tv.akamaized.net` | `akamaized.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `rum.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `be-at-home.s3.ap-northeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d1kx6hl0p7bemr.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `diagnostics-eudb.office.com` | `office.com` | subdomain | hagezi_ultimate |
| `dai.google.com` | `google.com` | subdomain | turkish_ad_hosts |
| `us1-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `aet.spotify.com` | `spotify.com` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d2n2qdkjbbe2l7.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `dgkytklfjrqkb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `kbox-analytics-backup.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `gamedot-adx-alb-1894220976.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `adwords.l.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `dftrqgmt6hzf2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `metrics.np.project-autocollect.cbae.dev.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_ultimate |
| `d16znfyk4io85v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d126kahie2ogx0.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `dx6uy6q3udhkj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `ad-elb-dev-1082185998.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `track-rever-sge0v3shknjn-474272693.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `tagcontrol-collector-v2-prod-1517665634.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `ruvideo.cdn.pandora.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d3vvrup2jpfiep.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d1ybdlg8aoufn.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `vn-adtech-prod-us-east-1-backend-creative.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `mmchart.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |

## lite

- Candidates: 3267
- exact popular domain: 0
- subdomain of popular: 3267
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1983 |
| `amazonaws.com` | 603 |
| `xiaomi.com` | 70 |
| `mi.com` | 48 |
| `azurewebsites.net` | 45 |
| `samsung.com` | 40 |
| `microsoft.com` | 39 |
| `tiktok.com` | 35 |
| `akamaized.net` | 30 |
| `newrelic.com` | 20 |
| `apple.com` | 19 |
| `reddit.com` | 19 |
| `netflix.com` | 18 |
| `amazon.com` | 17 |
| `azure.com` | 17 |
| `fastly.net` | 15 |
| `google.com` | 14 |
| `datadoghq.com` | 9 |
| `googleapis.com` | 9 |
| `ebay.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d169bbxks24g2u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `sp-prod-collector-lb-8027305.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3nz96k4xfpkvu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads.youtube.com` | `youtube.com` | subdomain | hagezi_normal |
| `d1bf1sb7ks8ojo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `appsflyer-events.vimeo.com` | `vimeo.com` | subdomain | hagezi_normal |
| `d2v02itv0y9u9t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2ers4gi7coxau.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `w40-reporting.reddit.com` | `reddit.com` | subdomain | hagezi_normal |
| `du8783wkf05yr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ad-stage-356375666.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `zitcha-snowplow.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2trpg4l6gqit0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2nq0f8d9ofdwv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2w9cdu84xc4eq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1cg2aopojxanm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d15gt9gwxw5wu0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1voskqidohxxs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `misc.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d18hqfm1ev805k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d39yds8oe4n4jq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `7q1z79gxsi.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_normal |
| `d1yyhdmsmo3k5p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dh5rg5aebo6yx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `appstore.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `snowplowprdnlb-1490493263.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `adserver-part-794439753.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3c0hjeoqmryl5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `analytics-elb-12538257.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2tvgfsghnrkwb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2j74sjmqqyf26.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1kttpj1t6674w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `de6jvomfbm0af.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d9qjkk0othy76.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `xp2023-pix.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `nba2k26-telemetry-prod-elb-589225582.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2o67tzzxkqap2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `app-analytics-978814483201.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `apiproxy-logging-s2-f564ba32bc88c7f9.elb.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d31o2k8hutiibd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4706
- exact popular domain: 2
- subdomain of popular: 4704
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2127 |
| `amazonaws.com` | 1008 |
| `xiaomi.com` | 209 |
| `epicgames.com` | 150 |
| `azurewebsites.net` | 131 |
| `microsoft.com` | 120 |
| `live.com` | 89 |
| `azure.com` | 68 |
| `mi.com` | 58 |
| `googleapis.com` | 50 |
| `akamaized.net` | 46 |
| `tiktok.com` | 42 |
| `amazon.com` | 40 |
| `google.com` | 39 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `fastly.net` | 23 |
| `netflix.com` | 23 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d169bbxks24g2u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `sp-prod-collector-lb-8027305.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `gomlab-log-17054681.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `crashlyticsreports-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d3nz96k4xfpkvu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `ads.youtube.com` | `youtube.com` | subdomain | hagezi_pro_plus |
| `d1bf1sb7ks8ojo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `appsflyer-events.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro_plus |
| `d2v02itv0y9u9t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2ers4gi7coxau.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `rum16.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro_plus |
| `ads.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `w40-reporting.reddit.com` | `reddit.com` | subdomain | hagezi_pro_plus |
| `pgtus5-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `du8783wkf05yr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ad-stage-356375666.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `zitcha-snowplow.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2trpg4l6gqit0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `pgtca1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `d2nq0f8d9ofdwv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2w9cdu84xc4eq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `telem-edge.smartscreen.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `noc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `d1cg2aopojxanm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1om9znyumzhxf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d15gt9gwxw5wu0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1voskqidohxxs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `misc.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d18hqfm1ev805k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d39yds8oe4n4jq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `7q1z79gxsi.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_pro_plus |
| `d1yyhdmsmo3k5p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `biz-eks-sentry-palb-181971106.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dh5rg5aebo6yx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `appstore.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `snowplowprdnlb-1490493263.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `metrics.np.clmject-sideswipe.cbae.dev.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus |
| `adserver-part-794439753.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3c0hjeoqmryl5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `analytics-elb-12538257.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 2980
- exact popular domain: 0
- subdomain of popular: 2980
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2037 |
| `googleapis.com` | 444 |
| `amazonaws.com` | 443 |
| `azurewebsites.net` | 18 |
| `substack.com` | 8 |
| `slack.com` | 7 |
| `zendesk.com` | 5 |
| `azure.com` | 4 |
| `linode.com` | 3 |
| `okta.com` | 2 |
| `tumblr.com` | 2 |
| `akamaized.net` | 1 |
| `auth0.com` | 1 |
| `cloudflare.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `sentry.io` | 1 |
| `spotify.com` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d8l4xxrfk9hyp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `cda-foundations.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5372585531-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `6772481451-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d1voskqidohxxs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3d6wi7c7pa6m0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `8621597056-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `drqizq79acwb026xmwjv.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d2tvgfsghnrkwb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1kttpj1t6674w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d9qjkk0othy76.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d31o2k8hutiibd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dzwiqz87ndg6p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dq06u9lt5akr2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2zbpgxs57sg1k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `7393710830-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d1jum8517nhtf1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2nz8k4xyoudsx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `holdings-412-wp.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `d1i3h541wbnrfi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d18j3cpsvifpk9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `be-at-home.s3.ap-northeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `dpjlvaveq1byu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2j45sh7zpklsw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1kx6hl0p7bemr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dtwpc9hq3m46p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d2n2qdkjbbe2l7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dgkytklfjrqkb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d3vbl8i5ilwqpv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d3j9d91vxmbmsx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dftrqgmt6hzf2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d16znfyk4io85v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d126kahie2ogx0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1198dzygjftam.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dx6uy6q3udhkj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d37npefr9ifq11.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d3vvrup2jpfiep.cloudfront.net` | `cloudfront.net` | subdomain | shadowwhisperer_malware |
| `1231150183-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d1ybdlg8aoufn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2j9wbvtre3hpn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |

## ultimate

- Candidates: 6960
- exact popular domain: 2
- subdomain of popular: 6958
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2966 |
| `amazonaws.com` | 1682 |
| `googleapis.com` | 549 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 169 |
| `epicgames.com` | 152 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `azure.com` | 68 |
| `apple.com` | 67 |
| `mi.com` | 60 |
| `akamaized.net` | 58 |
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
| `pgtus5-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `d2nq0f8d9ofdwv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `cda-foundations.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5372585531-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d1voskqidohxxs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `misc.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `drqizq79acwb026xmwjv.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d31o2k8hutiibd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `dq06u9lt5akr2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `7393710830-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d2nz8k4xyoudsx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `holdings-412-wp.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `alb-matomo-vls-1559573071.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1i3h541wbnrfi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `analytics2-meride-tv.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `be-at-home.s3.ap-northeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d1kx6hl0p7bemr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `diagnostics-eudb.office.com` | `office.com` | subdomain | hagezi_ultimate |
| `us1-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `aet.spotify.com` | `spotify.com` | subdomain | hagezi_ultimate |
| `d2n2qdkjbbe2l7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `dgkytklfjrqkb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `kbox-analytics-backup.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `gamedot-adx-alb-1894220976.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `adwords.l.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `dftrqgmt6hzf2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `metrics.np.project-autocollect.cbae.dev.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_ultimate |
| `d16znfyk4io85v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d126kahie2ogx0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `dx6uy6q3udhkj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `ad-elb-dev-1082185998.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `track-rever-sge0v3shknjn-474272693.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `tagcontrol-collector-v2-prod-1517665634.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `ruvideo.cdn.pandora.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d3vvrup2jpfiep.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, shadowwhisperer_malware |
| `d1ybdlg8aoufn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `vn-adtech-prod-us-east-1-backend-creative.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `mmchart.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5030019975-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `7393974552-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |

