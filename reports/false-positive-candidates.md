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

- Candidates: 3879
- exact popular domain: 2
- subdomain of popular: 3877
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2001 |
| `amazonaws.com` | 741 |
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
| `holdings-412-wp.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `ad-heros.com.s3-website-us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2j74sjmqqyf26.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d15gt9gwxw5wu0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ctrwow-prod-analytics-socketserver.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `dwnm2295blvjq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3d4gnv047l844.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2fnnovf9qvlf2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2eq4x4u2q3fwc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1m6l9dfulcyw7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `llhls-aka.livetech.shopee.com.my.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro |
| `client-analytics-ingress.apay.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `d199kwgcer5a6q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `gci-matomo-1676109296.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `pgtus2-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `analytics.bigdata.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `kbox-analytics-backup.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dtakdb1z5gq7e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2skqnrxz11esv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2zd0wa1vpt7j9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `jioads.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro |
| `staging.appapi.n.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `juno-error-reporter-prod-junoerrorreporters3bucke-5cza7ixi1zve.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `intranet.c3.bigdata-l7-trackservice.eup4xvxeqr.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d2o8i1jpfoso49.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1r08wok4169a5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `mkttag.ebay.com` | `ebay.com` | subdomain | hagezi_pro |
| `apiproxy-logging-s4-a123fa8d414246ea.elb.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `ads-api.vivo.com` | `vivo.com` | subdomain | hagezi_pro |
| `sentry.d.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `l4-metrics-agent-s1-56401ca284db905a.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `rum.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `line.ad-seek.biz.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d4ebx5h0p80bx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `analyticsdata.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `d1k4ozb5t9l7ci.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro, urlhaus |
| `dlvds9i67c60j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `prod-ew1-telemetry-cs-bucket.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `apiproxy-logging-s4-164762ccd0989fc7.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `pgteu3-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |

## everything

- Candidates: 8679
- exact popular domain: 2
- subdomain of popular: 8677
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 3201 |
| `amazonaws.com` | 1979 |
| `googleapis.com` | 566 |
| `xiaomi.com` | 272 |
| `azure.com` | 234 |
| `epicgames.com` | 196 |
| `azurewebsites.net` | 192 |
| `microsoft.com` | 178 |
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
| `d2j74sjmqqyf26.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `ctrwow-prod-analytics-socketserver.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `dwnm2295blvjq.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d1m6l9dfulcyw7.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `go.info.doordash.com` | `doordash.com` | subdomain | onehosts_xtra |
| `adoring-thompson-05755a.netlify.com` | `netlify.com` | subdomain | oisd_big |
| `pgtus2-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `staging.appapi.n.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `predownload-admin.g.mi.com` | `mi.com` | subdomain | onehosts_xtra |
| `apiproxy-logging-s4-a123fa8d414246ea.elb.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `prod.appnexus.map.fastly.net` | `fastly.net` | subdomain | hagezi_ultimate |
| `motel-rum-production-145699633.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d4ebx5h0p80bx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big |
| `dlvds9i67c60j.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `prod-ew1-telemetry-cs-bucket.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `apiproxy-logging-s4-164762ccd0989fc7.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d3ngt858zasqwf.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `idmb.feedback.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `sentry.zendesk.com` | `zendesk.com` | subdomain | onehosts_xtra |
| `d1u1byonn4po0b.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d3bbyfw7v2aifi.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `tm.barclays.co.uk` | `barclays.co.uk` | subdomain | onehosts_xtra |
| `cam-analytics-service-435433079.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d1r3ddyrqrmcjv.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `log-external-gateway.zoom.us` | `zoom.us` | subdomain | hagezi_ultimate, onehosts_xtra |
| `v3-fastupload.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d32t6p7tldxil2.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `ad.playstation.net` | `playstation.net` | subdomain | hagezi_ultimate |
| `cdn.fds-ssl.api.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, oisd_big |
| `7352232859-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d34opff713c3gh.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `1133104437-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `it-adt-playeranalytics-prod-lb-48df7ec15be9ee39.elb.eu-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `cbn14prdapp01-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `7931591024-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `measurement.us.lg.com` | `lg.com` | subdomain | hagezi_ultimate |
| `d3boleenfhg2gk.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `dzwiqz87ndg6p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `cirrus-full-snapshots-track-csv-v1-0-eu-prod.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1hnmxbg6rp2o6.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |

## lite

- Candidates: 3250
- exact popular domain: 0
- subdomain of popular: 3250
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1983 |
| `amazonaws.com` | 587 |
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
| `ad-heros.com.s3-website-us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2j74sjmqqyf26.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d15gt9gwxw5wu0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ctrwow-prod-analytics-socketserver.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `dwnm2295blvjq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3d4gnv047l844.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2fnnovf9qvlf2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2eq4x4u2q3fwc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1m6l9dfulcyw7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `llhls-aka.livetech.shopee.com.my.akamaized.net` | `akamaized.net` | subdomain | hagezi_normal |
| `client-analytics-ingress.apay.apple.com` | `apple.com` | subdomain | hagezi_normal |
| `d199kwgcer5a6q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `gci-matomo-1676109296.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `analytics.bigdata.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `kbox-analytics-backup.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dtakdb1z5gq7e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2skqnrxz11esv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2zd0wa1vpt7j9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `jioads.akamaized.net` | `akamaized.net` | subdomain | hagezi_normal |
| `d2o8i1jpfoso49.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1r08wok4169a5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mkttag.ebay.com` | `ebay.com` | subdomain | hagezi_normal |
| `apiproxy-logging-s4-a123fa8d414246ea.elb.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `ads-api.vivo.com` | `vivo.com` | subdomain | hagezi_normal |
| `l4-metrics-agent-s1-56401ca284db905a.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `rum.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `line.ad-seek.biz.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d4ebx5h0p80bx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1k4ozb5t9l7ci.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dlvds9i67c60j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `prod-ew1-telemetry-cs-bucket.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `apiproxy-logging-s4-164762ccd0989fc7.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1jd9usa22o1l7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d262g11wze3cwd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d27x9po2cfinm5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dvmdwmnyj3u4h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `duerzc3hf5let.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `adagiobanner.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `analytics.google.com` | `google.com` | subdomain | hagezi_normal |
| `d3qinhqny4thfo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4718
- exact popular domain: 2
- subdomain of popular: 4716
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2125 |
| `amazonaws.com` | 986 |
| `xiaomi.com` | 209 |
| `epicgames.com` | 191 |
| `azurewebsites.net` | 130 |
| `microsoft.com` | 120 |
| `live.com` | 89 |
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
| `netflix.com` | 23 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `holdings-412-wp.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `ad-heros.com.s3-website-us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2j74sjmqqyf26.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d15gt9gwxw5wu0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ctrwow-prod-analytics-socketserver.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `tunwalai-analytic-linux.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `dwnm2295blvjq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3d4gnv047l844.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2fnnovf9qvlf2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2eq4x4u2q3fwc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1m6l9dfulcyw7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3mq5i5bxc3hns.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `llhls-aka.livetech.shopee.com.my.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `mobile.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `client-analytics-ingress.apay.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `d199kwgcer5a6q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `gci-matomo-1676109296.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `pgtus2-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `analytics.bigdata.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `kbox-analytics-backup.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dtakdb1z5gq7e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2skqnrxz11esv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `telemetry.connect.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2zd0wa1vpt7j9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dzvdhp56mgzue.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `metrics.np.batsickle.cbae.dev.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus |
| `metrics.np.marokaject-sideswipe.cbae.dev.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus |
| `metrics.np.project-aenigmatis.cbae.dev.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus |
| `jioads.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `staging.appapi.n.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `juno-error-reporter-prod-junoerrorreporters3bucke-5cza7ixi1zve.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `intranet.c3.bigdata-l7-trackservice.eup4xvxeqr.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d2o8i1jpfoso49.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1r08wok4169a5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adm-adops.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `mkttag.ebay.com` | `ebay.com` | subdomain | hagezi_pro_plus |
| `apiproxy-logging-s4-a123fa8d414246ea.elb.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ads-api.vivo.com` | `vivo.com` | subdomain | hagezi_pro_plus |
| `sentry.d.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `l4-metrics-agent-s1-56401ca284db905a.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 3026
- exact popular domain: 0
- subdomain of popular: 3026
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2088 |
| `googleapis.com` | 444 |
| `amazonaws.com` | 438 |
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
| `dwnm2295blvjq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3ngt858zasqwf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1u1byonn4po0b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3bbyfw7v2aifi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `v3-fastupload.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d32t6p7tldxil2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `7352232859-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d34opff713c3gh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `1133104437-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `7931591024-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d3boleenfhg2gk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dzwiqz87ndg6p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1hnmxbg6rp2o6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d18e74vjvmvza1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3kpkrgd3aj4o7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `8272171760-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `dazqc4f140wtl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dnks065sb0ww6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `deaotd7swaf3q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dyj8pbcnat4xv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2ob4whwpjvvpa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2wlaiccqs7he1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d2d8qsxiai9qwj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `cae8pwvkdvz9lysyfx2j.s3.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `d3t3bxixsojwre.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1ybdlg8aoufn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `7931591024-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `5562595389-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `5221701910-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d2zh7okxrw0ix.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `anwim.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army |
| `cooltours.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d23xhr62nxa8qo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d37pempw0ijqri.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `l80j5odbxqr06iof9jpz.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d2t63xuowhr5jl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `5213963877-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `9452221371-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `exodi0-loskdjdh11.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `8862512280-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |

## ultimate

- Candidates: 7008
- exact popular domain: 2
- subdomain of popular: 7006
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 3013 |
| `amazonaws.com` | 1646 |
| `googleapis.com` | 550 |
| `xiaomi.com` | 209 |
| `epicgames.com` | 193 |
| `azurewebsites.net` | 168 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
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
| `d2j74sjmqqyf26.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ctrwow-prod-analytics-socketserver.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `dwnm2295blvjq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d1m6l9dfulcyw7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `pgtus2-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `staging.appapi.n.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `apiproxy-logging-s4-a123fa8d414246ea.elb.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `prod.appnexus.map.fastly.net` | `fastly.net` | subdomain | hagezi_ultimate |
| `motel-rum-production-145699633.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d4ebx5h0p80bx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dlvds9i67c60j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `prod-ew1-telemetry-cs-bucket.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `apiproxy-logging-s4-164762ccd0989fc7.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3ngt858zasqwf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `idmb.feedback.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d1u1byonn4po0b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d3bbyfw7v2aifi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `cam-analytics-service-435433079.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1r3ddyrqrmcjv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `log-external-gateway.zoom.us` | `zoom.us` | subdomain | hagezi_ultimate |
| `v3-fastupload.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d32t6p7tldxil2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `ad.playstation.net` | `playstation.net` | subdomain | hagezi_ultimate |
| `cdn.fds-ssl.api.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `7352232859-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d34opff713c3gh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `1133104437-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `it-adt-playeranalytics-prod-lb-48df7ec15be9ee39.elb.eu-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `7931591024-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `measurement.us.lg.com` | `lg.com` | subdomain | hagezi_ultimate |
| `d3boleenfhg2gk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `dzwiqz87ndg6p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `cirrus-full-snapshots-track-csv-v1-0-eu-prod.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1hnmxbg6rp2o6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `vodus-api-serverless.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `adattributionservice.itunes.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `t5.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d18e74vjvmvza1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `ads-setu-proxy-eu.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `d3kpkrgd3aj4o7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |

