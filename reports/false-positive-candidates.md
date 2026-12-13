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
| `amazonaws.com` | 706 |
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
| `akamaized.net` | 25 |
| `linkedin.com` | 25 |
| `reddit.com` | 21 |
| `azure.com` | 18 |
| `fastly.net` | 15 |
| `spotify.com` | 13 |
| `datadoghq.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d31xqmzex8ubh8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `brc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `us1-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `freshatl.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `lb-analytics-ingest-1486152707.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `client-telemetry.roblox.com` | `roblox.com` | subdomain | hagezi_pro |
| `d11p7gi4d9x2s0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1w24oanovvxvg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2cli4kgl5uxre.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3asksgk2foh5m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2bzw8l67tx95w.cloudfront.net` | `cloudfront.net` | subdomain | phishing_filter |
| `d1dh1ip0i1pv81.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `iot-cn-logser.realme.com` | `realme.com` | subdomain | hagezi_pro |
| `d3eub2e21dc6h0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d11w14257901lw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `campaign-uploads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2vvyk8pqw001z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dh4694oqun6pp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dzpu6za66svjl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `vn-pdn-beta-us-east-1-media-metrics.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d32suzlk3an1bu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2ohmkyg5w2c18.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `biowebb-data.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `mads-eu.amazon.com` | `amazon.com` | subdomain | hagezi_pro |
| `d3lvr7yuk4uaui.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1jnah55gjr3f2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dgu9g3a2kzqx2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `pgteu1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `dcbbwymp1bhlf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `fls-eu.amazon.com` | `amazon.com` | subdomain | hagezi_pro |
| `d1jq9nooxeft24.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d39yds8oe4n4jq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d20kffh39acpue.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `awsgouu.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `sdk-collector-prod-723125464.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2w92zbcg4cwxr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `vortex-win.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `d1ebha2k07asm5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1sj3yrs7ojvv7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3jdulus8lb392.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7615
- exact popular domain: 2
- subdomain of popular: 7613
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2520 |
| `amazonaws.com` | 1854 |
| `googleapis.com` | 571 |
| `xiaomi.com` | 240 |
| `azure.com` | 232 |
| `azurewebsites.net` | 189 |
| `microsoft.com` | 176 |
| `windows.com` | 120 |
| `apple.com` | 99 |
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
| `d31xqmzex8ubh8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big |
| `brc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d1w24oanovvxvg.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `d1dh1ip0i1pv81.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3eub2e21dc6h0.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d11w14257901lw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big |
| `d11awh6qzkjdxh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dcbbwymp1bhlf.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `vortex-win.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `doh20prdapp01-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `d36u3psykfwy91.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `defppmasu35cw.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1n5jb3yqcxwp.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d10ce3z4vbhcdd.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `trackers-1816877321.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `stamen-tiles-b.a.ssl.fastly.net` | `fastly.net` | subdomain | onehosts_xtra |
| `event.salesforce.com` | `salesforce.com` | subdomain | hagezi_ultimate |
| `reco.chase.com` | `chase.com` | subdomain | onehosts_xtra |
| `adtheorent-html5-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `rddiagnostics-g-no-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `tj1.stagingouter.pay.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `events.shazam.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `cdn.fds-ssl.api.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, oisd_big |
| `dl1d2m8ri9v3j.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra, steven_black |
| `event.api.np.km.playstation.net` | `playstation.net` | subdomain | hagezi_ultimate |
| `b-graph-fallback.facebook.com` | `facebook.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `z-p15.i.instagram.com` | `instagram.com` | subdomain | onehosts_xtra |
| `d2k487jakgs1mb.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `souzacambos.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `ct-logs-385759858167.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3lcz8vpax4lo2.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, frellwit_swedish, hagezi_ultimate, oisd_big, onehosts_xtra |
| `eu-mobile.events.data.microsoft.com` | `microsoft.com` | subdomain | adrules_china, turkish_ad_hosts |
| `global-ad-pri-alisgp.alb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `vn-adtech-beta-us-east-1-content-metadata.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `bgp.fe01.c3.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `d3x0jb14w6nqz.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `vmss-clarity-ingest-eus-g.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d13qwbj37sfx89.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big |
| `bv-analytics-js-qa.s3.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big |
| `d1m383qkjwdfx0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |

## family

- Candidates: 5851
- exact popular domain: 6
- subdomain of popular: 5845
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2726 |
| `amazonaws.com` | 1176 |
| `googleapis.com` | 499 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 139 |
| `microsoft.com` | 122 |
| `live.com` | 89 |
| `azure.com` | 68 |
| `fastly.net` | 65 |
| `mi.com` | 58 |
| `akamaized.net` | 46 |
| `tiktok.com` | 42 |
| `amazon.com` | 41 |
| `apple.com` | 41 |
| `google.com` | 40 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `epicgames.com` | 21 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d31xqmzex8ubh8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `brc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `us1-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `lb-analytics-ingest-1486152707.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dns2.nextdns.io` | `nextdns.io` | subdomain | hagezi_doh_vpn_bypass |
| `client-telemetry.roblox.com` | `roblox.com` | subdomain | hagezi_pro_plus |
| `d1w24oanovvxvg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1dh1ip0i1pv81.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3eub2e21dc6h0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d11w14257901lw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dzpu6za66svjl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2ohmkyg5w2c18.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3lvr7yuk4uaui.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dcbbwymp1bhlf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vortex-win.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `azure-docu-analytics.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d36u3psykfwy91.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d686t2bj5h7p3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `defppmasu35cw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d352tgqw31sbte.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d1n5jb3yqcxwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d10ce3z4vbhcdd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2ykons4g8jre6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dms7yqhyczmjt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `guyrhsjji.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `trackers-1816877321.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dns.cloudflare.com` | `cloudflare.com` | subdomain | hagezi_doh_vpn_bypass |
| `tgtus1-excel-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `1231150183-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `i4frgxs0s5.execute-api.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_doh_vpn_bypass |
| `1181782394-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `federatedanalytics.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `dzupi9b81okew.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `btf-analytics.s3.dualstack.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `metrics.ingest.monitor.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `rddiagnostics-g-no-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d3sof4x9nlmbgy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `tj1.stagingouter.pay.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `cdn.fds-ssl.api.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `dl1d2m8ri9v3j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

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
| `d31xqmzex8ubh8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `freshatl.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `lb-analytics-ingest-1486152707.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `client-telemetry.roblox.com` | `roblox.com` | subdomain | hagezi_normal |
| `d11p7gi4d9x2s0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1w24oanovvxvg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2cli4kgl5uxre.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3asksgk2foh5m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1dh1ip0i1pv81.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `iot-cn-logser.realme.com` | `realme.com` | subdomain | hagezi_normal |
| `d3eub2e21dc6h0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d11w14257901lw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `campaign-uploads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2vvyk8pqw001z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dh4694oqun6pp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dzpu6za66svjl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-pdn-beta-us-east-1-media-metrics.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d32suzlk3an1bu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2ohmkyg5w2c18.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `biowebb-data.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `mads-eu.amazon.com` | `amazon.com` | subdomain | hagezi_normal |
| `d3lvr7yuk4uaui.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1jnah55gjr3f2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dgu9g3a2kzqx2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dcbbwymp1bhlf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1jq9nooxeft24.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d39yds8oe4n4jq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d20kffh39acpue.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `awsgouu.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `sdk-collector-prod-723125464.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2w92zbcg4cwxr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1ebha2k07asm5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1sj3yrs7ojvv7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3jdulus8lb392.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2moz0h55szev9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `azure-docu-analytics.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `d3rt1990lpmkn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `da656buijq2gw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d199kwgcer5a6q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d36u3psykfwy91.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4421
- exact popular domain: 2
- subdomain of popular: 4419
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2112 |
| `amazonaws.com` | 937 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 131 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 65 |
| `mi.com` | 58 |
| `googleapis.com` | 49 |
| `akamaized.net` | 45 |
| `tiktok.com` | 42 |
| `amazon.com` | 40 |
| `apple.com` | 39 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 24 |
| `epicgames.com` | 21 |
| `fastly.net` | 20 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `collector-proxy-alb-1947005326.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d31xqmzex8ubh8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `brc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `us1-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `freshatl.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `lb-analytics-ingest-1486152707.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `client-telemetry.roblox.com` | `roblox.com` | subdomain | hagezi_pro_plus |
| `d11p7gi4d9x2s0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1w24oanovvxvg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2cli4kgl5uxre.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `appservice-diagnostics-par.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d3asksgk2foh5m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2bzw8l67tx95w.cloudfront.net` | `cloudfront.net` | subdomain | phishing_filter |
| `d1dh1ip0i1pv81.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `iot-cn-logser.realme.com` | `realme.com` | subdomain | hagezi_pro_plus |
| `d3eub2e21dc6h0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d11w14257901lw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `corporateforms.americanexpress.com` | `americanexpress.com` | subdomain | hagezi_pro_plus |
| `campaign-uploads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2vvyk8pqw001z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dh4694oqun6pp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dzpu6za66svjl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vn-pdn-beta-us-east-1-media-metrics.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `sentry-alb-1471465543.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d32suzlk3an1bu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2ohmkyg5w2c18.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `biowebb-data.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `mads-eu.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `d3lvr7yuk4uaui.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1jnah55gjr3f2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dgu9g3a2kzqx2.cloudfront.net` | `cloudfront.net` | subdomain | dandelion_antimalware, hagezi_pro_plus |
| `pgteu1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `dcbbwymp1bhlf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `fls-eu.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `d1jq9nooxeft24.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d39yds8oe4n4jq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d20kffh39acpue.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `awsgouu.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `sdk-collector-prod-723125464.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2w92zbcg4cwxr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1063
- exact popular domain: 0
- subdomain of popular: 1063
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `googleapis.com` | 450 |
| `amazonaws.com` | 387 |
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
| `guyrhsjji.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `blooming.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `1231150183-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1181782394-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dzupi9b81okew.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `souzacambos.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `disney-pj0u171a-plus.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `7141904836-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1182226525-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `4hf34dkvmvmp99pzrdlo48d75r67sk.s3.eu-south-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `8451899018-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8842201358-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6751764238-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8883141920-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `izgse83lunqqeajesn8d.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `8883105605-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6423109500-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `nuel0crx.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `5253001601-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `fk0ctu1b2l63n0.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `5222988598-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6252407023-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2fo9yh31da4qi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `8992214210-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8862768766-miejsca.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `uihguxda893-uy-zns3i.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d5ou3dytze6uf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `6842441133-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `jxa0xelq0d0xvb5zauoc.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `b90yos5l-2jmvflsqwtd.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dvjqvdfujjvvkuyvhjqdvbjcmioljbhjmijq.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | ublock_badware |
| `cae8pwvkdvz9lysyfx2j.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `apple-icloud.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army, phishing_filter |
| `5273128026-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dzbkl37t8az8q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d27qdop2sa027t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `1133050440-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dtibxkenzotu1k-xw3rs.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `5213958333-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5252965656-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 5920
- exact popular domain: 2
- subdomain of popular: 5918
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2312 |
| `amazonaws.com` | 1512 |
| `googleapis.com` | 555 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 165 |
| `microsoft.com` | 95 |
| `live.com` | 93 |
| `apple.com` | 65 |
| `azure.com` | 65 |
| `mi.com` | 60 |
| `akamaized.net` | 59 |
| `amazon.com` | 48 |
| `google.com` | 48 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `hubspot.com` | 26 |
| `fastly.net` | 25 |
| `reddit.com` | 25 |
| `epicgames.com` | 22 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d31xqmzex8ubh8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `brc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `us1-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `lb-analytics-ingest-1486152707.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `client-telemetry.roblox.com` | `roblox.com` | subdomain | hagezi_ultimate |
| `d1w24oanovvxvg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `c360.booking.com` | `booking.com` | subdomain | hagezi_ultimate |
| `d1dh1ip0i1pv81.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3eub2e21dc6h0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d11w14257901lw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d11awh6qzkjdxh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dzpu6za66svjl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2ohmkyg5w2c18.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3lvr7yuk4uaui.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dcbbwymp1bhlf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `vortex-win.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `azure-docu-analytics.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d36u3psykfwy91.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `defppmasu35cw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1n5jb3yqcxwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d10ce3z4vbhcdd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2ykons4g8jre6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dms7yqhyczmjt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `guyrhsjji.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `trackers-1816877321.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `event.salesforce.com` | `salesforce.com` | subdomain | hagezi_ultimate |
| `blooming.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `tgtus1-excel-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `1231150183-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1181782394-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `federatedanalytics.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `dzupi9b81okew.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `btf-analytics.s3.dualstack.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `rddiagnostics-g-no-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `d3sof4x9nlmbgy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `tj1.stagingouter.pay.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `events.shazam.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `cdn.fds-ssl.api.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `dl1d2m8ri9v3j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `event.api.np.km.playstation.net` | `playstation.net` | subdomain | hagezi_ultimate |

