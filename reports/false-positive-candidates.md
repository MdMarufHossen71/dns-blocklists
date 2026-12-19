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

- Candidates: 3812
- exact popular domain: 2
- subdomain of popular: 3810
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2000 |
| `amazonaws.com` | 743 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 61 |
| `mi.com` | 57 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 36 |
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
| `d235m8fpdlskx9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2db10c4rkv9vb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2s9nyc35a225l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1su7676ffyt2e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `prd-dvc-pod3-telemetry-alb-podlb-2098002532.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2nz8k4xyoudsx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d5xsfddfzb99g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `trk.pinterest.com` | `pinterest.com` | subdomain | hagezi_pro |
| `d.dropbox.com` | `dropbox.com` | subdomain | hagezi_pro |
| `teamproject.substack.com` | `substack.com` | subdomain | hagezi_pro |
| `dmxhgf4zuwdvu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2kpucccxrl97x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `metrics-fe-eu1.hubspot.com` | `hubspot.com` | subdomain | hagezi_pro |
| `d1myn4ixnn41tz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `office.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `rddiagnostics-g-ca-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `drulilqe8wg66.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `analytics-applications-56e364260c3db022.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `usc-onenote-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `d36gnquzy6rtyp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d359rg6zejsvwi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `crash.steampowered.com` | `steampowered.com` | subdomain | hagezi_pro |
| `d3vebqdofhigrn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1igvjcl1gjs62.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2w9cdu84xc4eq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3rb9wasp2y8gw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `deisd5o6v8rgq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `iot-ru-logser.realme.com` | `realme.com` | subdomain | hagezi_pro |
| `w.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d2e0sxz09bo7k2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `sentry.pt.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `nifty-tracking-eastus-ext.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro |
| `event-collector-prod-use1-1328100352.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d162h6x3rxav67.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2vwsmst56j4zq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d18ql5xgy7gz3p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1udjti6mtxz9q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `sentry-512737696.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1m383qkjwdfx0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2pf0ys5xus6n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7657
- exact popular domain: 2
- subdomain of popular: 7655
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2529 |
| `amazonaws.com` | 1894 |
| `googleapis.com` | 570 |
| `xiaomi.com` | 240 |
| `azure.com` | 232 |
| `azurewebsites.net` | 186 |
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
| `tiktok.com` | 48 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `sp.ltassrv.com.s3.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big |
| `teamproject.substack.com` | `substack.com` | subdomain | hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, ublock_badware |
| `workdrive-metricslogs-uswest2.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `twittermoms.s3.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big |
| `d2u9nuq84jlbj2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `stada-gtm-tagging.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `nifty-tracking-eastus-ext.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate |
| `logs.ca-central-1.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `d1udjti6mtxz9q.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, hagezi_ultimate |
| `access-authority-9665f7a.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2o8i1jpfoso49.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d7dza8s7j2am6.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `alexa-sitestats.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, peter_lowe, steven_black |
| `ad-interactions-prod-lb-773417274.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `click.em.blizzard.com` | `blizzard.com` | subdomain | peter_lowe, steven_black |
| `gtm.firefox.com` | `firefox.com` | subdomain | hagezi_ultimate |
| `6772222301-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `global-ad-intl-pri-alisgp.alb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `dv0uonokej56p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big |
| `firebasecrashlyticssymbols.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `8522399666-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d18b5y9gp0lr93.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `inference-app-gateway.eastus2.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d1bkis4ydqgspg.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `s3-2-w.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big |
| `ascent-auto-logs-prod.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `rad.live.com` | `live.com` | subdomain | abpvn, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra, steven_black |
| `dtv5ske218f44.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d10lpsik1i8c69.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `gateway-ink.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `iot-cn-logser.realme.com` | `realme.com` | subdomain | hagezi_ultimate |
| `cac-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d1nubxdgom3wqt.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `servicedataoffice.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `nil-kpe7xk2n2jxj.s3.dualstack.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `intra-frostbank-web-staging.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army, phishing_filter |
| `d1rkf0bq85yx06.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `us01-log-gateway-oh1.zoom.us` | `zoom.us` | subdomain | hagezi_ultimate |
| `visualcreates3.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d1uy7uzra011au.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big |

## family

- Candidates: 5880
- exact popular domain: 6
- subdomain of popular: 5874
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2725 |
| `amazonaws.com` | 1217 |
| `googleapis.com` | 498 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 137 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 69 |
| `fastly.net` | 65 |
| `mi.com` | 58 |
| `akamaized.net` | 44 |
| `amazon.com` | 41 |
| `apple.com` | 41 |
| `tiktok.com` | 41 |
| `google.com` | 40 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `hubspot.com` | 18 |
| `epicgames.com` | 17 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2db10c4rkv9vb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `prd-dvc-pod3-telemetry-alb-podlb-2098002532.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `osm-ads-aka.delivery.roku.com.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `d.dropbox.com` | `dropbox.com` | subdomain | hagezi_pro_plus |
| `teamproject.substack.com` | `substack.com` | subdomain | hagezi_pro_plus, ublock_badware |
| `dmxhgf4zuwdvu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `office.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d3io1nwn7moznt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `dqwow4xvbctco.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `collector-apis-1580790986.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `deisd5o6v8rgq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `stada-gtm-tagging.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `nifty-tracking-eastus-ext.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `d162h6x3rxav67.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1udjti6mtxz9q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1m383qkjwdfx0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2o8i1jpfoso49.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `admob.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d7dza8s7j2am6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `alexa-sitestats.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus, peter_lowe |
| `ad-interactions-prod-lb-773417274.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `optimize.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `click.em.blizzard.com` | `blizzard.com` | subdomain | peter_lowe |
| `d2nwen82kufxls.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `gtm.firefox.com` | `firefox.com` | subdomain | hagezi_pro_plus |
| `6772222301-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `global-ad-intl-pri-alisgp.alb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `vmss-clarity-tag-gwc.germanywestcentral.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `d14zhsq5aop7ap.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2wzl9lnvjz3bh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `lq2ikjasdjke.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `dv0uonokej56p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `fn-b2-prd-analytics-app.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d27gjdz6d6am3b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `mibi.api.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `wppagema.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army, phishing_filter |
| `7q1z79gxsi.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_pro_plus |
| `d1m65n7jd8cznd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `be.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `8522399666-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |

## lite

- Candidates: 3209
- exact popular domain: 0
- subdomain of popular: 3209
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1984 |
| `amazonaws.com` | 587 |
| `xiaomi.com` | 70 |
| `azurewebsites.net` | 47 |
| `mi.com` | 46 |
| `samsung.com` | 40 |
| `microsoft.com` | 35 |
| `tiktok.com` | 35 |
| `apple.com` | 20 |
| `newrelic.com` | 20 |
| `akamaized.net` | 19 |
| `reddit.com` | 19 |
| `amazon.com` | 16 |
| `azure.com` | 14 |
| `fastly.net` | 14 |
| `google.com` | 14 |
| `googleapis.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |
| `substack.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d235m8fpdlskx9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2db10c4rkv9vb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2s9nyc35a225l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1su7676ffyt2e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `prd-dvc-pod3-telemetry-alb-podlb-2098002532.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2nz8k4xyoudsx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d5xsfddfzb99g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `trk.pinterest.com` | `pinterest.com` | subdomain | hagezi_normal |
| `d.dropbox.com` | `dropbox.com` | subdomain | hagezi_normal |
| `target-us.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `teamproject.substack.com` | `substack.com` | subdomain | hagezi_normal |
| `dmxhgf4zuwdvu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2kpucccxrl97x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `beacon-4.newrelic.com` | `newrelic.com` | subdomain | hagezi_normal |
| `d1myn4ixnn41tz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `rddiagnostics-g-ca-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `drulilqe8wg66.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `analytics-applications-56e364260c3db022.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d36gnquzy6rtyp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d359rg6zejsvwi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3vebqdofhigrn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1igvjcl1gjs62.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2w9cdu84xc4eq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3rb9wasp2y8gw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `deisd5o6v8rgq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `iot-ru-logser.realme.com` | `realme.com` | subdomain | hagezi_normal |
| `d2e0sxz09bo7k2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `nifty-tracking-eastus-ext.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_normal |
| `event-collector-prod-use1-1328100352.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2vwsmst56j4zq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d18ql5xgy7gz3p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1udjti6mtxz9q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1m383qkjwdfx0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2pf0ys5xus6n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2o8i1jpfoso49.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `pushd-android-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `posthog-prd-alb-2110367584.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `rtb-us-west.linkedin.com` | `linkedin.com` | subdomain | hagezi_normal |
| `d7dza8s7j2am6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `azure-docu-analytics.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4446
- exact popular domain: 2
- subdomain of popular: 4444
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2111 |
| `amazonaws.com` | 975 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 127 |
| `microsoft.com` | 120 |
| `live.com` | 89 |
| `azure.com` | 66 |
| `mi.com` | 58 |
| `googleapis.com` | 49 |
| `akamaized.net` | 43 |
| `tiktok.com` | 41 |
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
| `d235m8fpdlskx9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2db10c4rkv9vb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `infinitedata-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d2s9nyc35a225l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1su7676ffyt2e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `prd-dvc-pod3-telemetry-alb-podlb-2098002532.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2nz8k4xyoudsx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d5xsfddfzb99g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `trk.pinterest.com` | `pinterest.com` | subdomain | hagezi_pro_plus |
| `osm-ads-aka.delivery.roku.com.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `d.dropbox.com` | `dropbox.com` | subdomain | hagezi_pro_plus |
| `teamproject.substack.com` | `substack.com` | subdomain | hagezi_pro_plus |
| `dmxhgf4zuwdvu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2kpucccxrl97x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `metrics-fe-eu1.hubspot.com` | `hubspot.com` | subdomain | hagezi_pro_plus |
| `d1myn4ixnn41tz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `analytics-vipui-alb-659721234.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `office.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `rddiagnostics-g-ca-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `drulilqe8wg66.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `analytics-applications-56e364260c3db022.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `usc-onenote-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `d36gnquzy6rtyp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d359rg6zejsvwi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `lpx-analytics-p01-central1.bbyus-ana-inspire-p01.ana-inspire-p01.gcp.bestbuy.com` | `bestbuy.com` | subdomain | hagezi_pro_plus |
| `crash.steampowered.com` | `steampowered.com` | subdomain | hagezi_pro_plus |
| `d3vebqdofhigrn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1igvjcl1gjs62.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2w9cdu84xc4eq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `k8s-sentryin-sentry-3dbc88579c-1400162058.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3rb9wasp2y8gw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `collector-apis-1580790986.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `deisd5o6v8rgq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `iot-ru-logser.realme.com` | `realme.com` | subdomain | hagezi_pro_plus |
| `d88f3ym7dkyv7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `collector-proxy-alb-1947005326.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `tag-front-109618467.sa-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `w.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `stada-gtm-tagging.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d2e0sxz09bo7k2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1110
- exact popular domain: 0
- subdomain of popular: 1110
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `googleapis.com` | 449 |
| `amazonaws.com` | 428 |
| `cloudfront.net` | 184 |
| `azurewebsites.net` | 18 |
| `substack.com` | 8 |
| `zendesk.com` | 6 |
| `azure.com` | 5 |
| `slack.com` | 5 |
| `tumblr.com` | 2 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `monday.com` | 1 |
| `sentry.io` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `teamproject.substack.com` | `substack.com` | subdomain | hagezi_tif, ublock_badware |
| `f65f92dc-28ab-4274-8d71-f77a2bd0f786.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `access-authority-9665f7a.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `6772222301-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `wppagema.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army, phishing_filter |
| `8522399666-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dv25cfe4fmu5k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1jx91fkjwii2q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `servicedataoffice.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `brunoespiao2.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, stalkerware |
| `nil-kpe7xk2n2jxj.s3.dualstack.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `intra-frostbank-web-staging.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army, phishing_filter |
| `6151815281-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `visualcreates3.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `median-spread-pct-last-bid-ask-spread-pct-30-43.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `web3projects.substack.com` | `substack.com` | subdomain | hagezi_tif, ublock_badware |
| `lkbg61hdsk4xl1zw.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `0pd8lppj1gfoba4.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `1133078510-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6783194258-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `axvznuamykgj4e.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `creditas-zb.sentry.io` | `sentry.io` | subdomain | phishing_filter |
| `d2v6ycjbdzo6ui.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1pplo45p828lj.cloudfront.net` | `cloudfront.net` | subdomain | dandelion_antimalware, hagezi_tif |
| `d16ss8y2j4y0ni.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `yihb-und-ugf.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d1209brpqetpa4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `grail-weave-saffron-5e6ff150.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `7922037564-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dtibxkenzotu1k-xw3rs.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d1z0mfyqx7ypd2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1v7zp4iefx112.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1bs2xyipmmosn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `1231517347-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `param0untplus.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `edlnc255s2q.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, stalkerware |
| `9tz631ay0bju.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `5372585531-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6zas4ci1veizbny.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `zjaiz9azlxj-eaugaj4f.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 5962
- exact popular domain: 2
- subdomain of popular: 5960
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2321 |
| `amazonaws.com` | 1553 |
| `googleapis.com` | 554 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 163 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 66 |
| `azure.com` | 65 |
| `mi.com` | 60 |
| `akamaized.net` | 57 |
| `amazon.com` | 48 |
| `google.com` | 48 |
| `linkedin.com` | 47 |
| `tiktok.com` | 43 |
| `samsung.com` | 37 |
| `hubspot.com` | 26 |
| `fastly.net` | 25 |
| `reddit.com` | 25 |
| `facebook.com` | 21 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2db10c4rkv9vb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `prd-dvc-pod3-telemetry-alb-podlb-2098002532.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `osm-ads-aka.delivery.roku.com.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `d.dropbox.com` | `dropbox.com` | subdomain | hagezi_ultimate |
| `teamproject.substack.com` | `substack.com` | subdomain | hagezi_tif, hagezi_ultimate, ublock_badware |
| `dmxhgf4zuwdvu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `workdrive-metricslogs-uswest2.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `f65f92dc-28ab-4274-8d71-f77a2bd0f786.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2u9nuq84jlbj2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `collector-apis-1580790986.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `deisd5o6v8rgq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `stada-gtm-tagging.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `nifty-tracking-eastus-ext.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate |
| `d162h6x3rxav67.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1udjti6mtxz9q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1m383qkjwdfx0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `access-authority-9665f7a.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2o8i1jpfoso49.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `admob.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d7dza8s7j2am6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `alexa-sitestats.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `ad-interactions-prod-lb-773417274.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `optimize.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `gtm.firefox.com` | `firefox.com` | subdomain | hagezi_ultimate |
| `6772222301-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `global-ad-intl-pri-alisgp.alb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `vmss-clarity-tag-gwc.germanywestcentral.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate |
| `d14zhsq5aop7ap.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2wzl9lnvjz3bh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `lq2ikjasdjke.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `dv0uonokej56p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `fn-b2-prd-analytics-app.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `firebasecrashlyticssymbols.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `mibi.api.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `wppagema.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army, phishing_filter |
| `7q1z79gxsi.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_ultimate |
| `chromereporting-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `be.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `8522399666-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dv25cfe4fmu5k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |

