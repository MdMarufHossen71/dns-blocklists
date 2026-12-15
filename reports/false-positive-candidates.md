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

- Candidates: 3781
- exact popular domain: 2
- subdomain of popular: 3779
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2000 |
| `amazonaws.com` | 710 |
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
| `eu-ic3.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `newkste4a144.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `horus-prod-collector-ext-alb-864123751.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d32kwu6pkckni5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2bxqnokimz7h9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2jycu2xjxmle1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `jpwinsup-mslog-plausible.japaneast.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro |
| `rog-telemetry-api-dndmh0bge9ggbqeq.canadacentral-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `d32bug9eb0g0bh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `alimentiumconnectwebapi.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_filter |
| `d3w0arvvki19jt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3qeaw5w9eu3lm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3cl0ipbob7kki.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `adserver-pub1-272401888.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d276dyxkw9wo01.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1tru86qrby720.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1snv67wdds0p2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `analytics-exp-i18n.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro |
| `d2fuc4clr7gvcn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `bup.bankofamerica.com` | `bankofamerica.com` | subdomain | hagezi_pro |
| `d2z51a9spn09cw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `appsflyer-events.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro |
| `d1tizxwina1bjc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `telem13.data.ea.com` | `ea.com` | subdomain | hagezi_pro |
| `server-side-tagging-alb-1532029273.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dse-collector-prod-759036150.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `analyticssuitefrontend-pa.clients6.google.com` | `google.com` | subdomain | hagezi_pro |
| `d1m383qkjwdfx0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ieluqbvv.telemetry.connect.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1i4rchxg0yau7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `zwbufziw6o4q92.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `rum.us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `client-analytics-ingress.apay.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `ads-useast2a.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro |
| `d2dkurdav21mkk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ad-report-587501361.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d39hdzmeufnl50.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d28u86vqawvw52.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d264dxqvolp03e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `growth-performance.revolut.com` | `revolut.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7623
- exact popular domain: 2
- subdomain of popular: 7621
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2527 |
| `amazonaws.com` | 1859 |
| `googleapis.com` | 570 |
| `xiaomi.com` | 240 |
| `azure.com` | 232 |
| `azurewebsites.net` | 189 |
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
| `d163fqiuv18rgj.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `statics-marketingsites-eus-ms-com.akamaized.net` | `akamaized.net` | subdomain | steven_black |
| `d32bug9eb0g0bh.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `setupussser-9prwbpa9-be47hwyc.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d1tru86qrby720.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `bn3sch020010635.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `5512572357-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `metrics.redhat.com` | `redhat.com` | subdomain | adguard_dns_filter, adrules_china |
| `azure-storage-billing.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `dzfq4ouujrxm8.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `googleadapis.l.google.com` | `google.com` | subdomain | adrules_china, onehosts_xtra |
| `dc44qjwal3p07.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d2p8taqyjofgrq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, steven_black |
| `appkontrol.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `d3srxd2wvksmqd.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d3zd5ejbi4l9w.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `adm-adops.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `cdn.exp.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d1i1d9hx0883rq.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1mib12jcgwmnv.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, hagezi_ultimate |
| `dgyrizngtcfck.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d2cfjncbaa70hr.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `8821255308-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3dq75ilej3qlf.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `mcs-va.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate, onehosts_xtra, peter_lowe, steven_black, turkish_ad_hosts |
| `d188m5xxcpvuue.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `adsense.google.com` | `google.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `vn-pdn-prod-us-east-1-media-metrics.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `ec2-23-22-126-183.compute-1.amazonaws.com` | `amazonaws.com` | subdomain | dandelion_antimalware, oisd_big, onehosts_xtra |
| `in-ilockcardf.realme.com` | `realme.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d32gix1g9cqv9i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `tucker-group.slack.com` | `slack.com` | subdomain | hagezi_tif |
| `search-item-tracking-74-ftnlq4cylou64mfkehzi3dwly4.us-east-1.es.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `5211725145-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `vodus-api.azurewebsites.net` | `azurewebsites.net` | subdomain | adrules_china, hagezi_ultimate, onehosts_xtra, steven_black |
| `smetrics.linode.com` | `linode.com` | subdomain | adguard_dns_filter, adrules_china |
| `8862768766-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dmw2pzbenclyd.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `logs.eu-west-2.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `d3k7763f4wtqhq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |

## family

- Candidates: 5861
- exact popular domain: 6
- subdomain of popular: 5855
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2730 |
| `amazonaws.com` | 1188 |
| `googleapis.com` | 498 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 140 |
| `microsoft.com` | 122 |
| `live.com` | 89 |
| `azure.com` | 68 |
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
| `nwastr.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `d2l8ecyep2zqrd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `eu-ic3.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `horus-prod-collector-ext-alb-864123751.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d163fqiuv18rgj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_gambling_mini |
| `d2bxqnokimz7h9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d32bug9eb0g0bh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adserver-pub1-272401888.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1tru86qrby720.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `frigginpaketyo.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_doh_vpn_bypass |
| `d2le8qewapxu2f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `5512572357-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d2fuc4clr7gvcn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `azure-storage-billing.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `8911600128-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `mtv-prod-ads-web.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d264dxqvolp03e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dataplane.rum.il-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2pozfvrp52dk4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2p8taqyjofgrq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `appkontrol.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3srxd2wvksmqd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3zd5ejbi4l9w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adm-adops.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1knlcciaohl5s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `dct4jph3as9lp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `cdn.exp.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d1i1d9hx0883rq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1mib12jcgwmnv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dgyrizngtcfck.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `8821255308-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d3dq75ilej3qlf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `mcs-va.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus, peter_lowe |
| `sis-analytics-web-prod-eastus2-app.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `t17.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `5922058654-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d188m5xxcpvuue.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adsense.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `vn-pdn-prod-us-east-1-media-metrics.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2snllh8r7h5xe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |

## lite

- Candidates: 3208
- exact popular domain: 0
- subdomain of popular: 3208
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1984 |
| `amazonaws.com` | 584 |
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
| `newkste4a144.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `horus-prod-collector-ext-alb-864123751.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d32kwu6pkckni5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2bxqnokimz7h9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2jycu2xjxmle1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `jpwinsup-mslog-plausible.japaneast.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_normal |
| `rog-telemetry-api-dndmh0bge9ggbqeq.canadacentral-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `d32bug9eb0g0bh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3w0arvvki19jt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3qeaw5w9eu3lm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3cl0ipbob7kki.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `adserver-pub1-272401888.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d276dyxkw9wo01.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1tru86qrby720.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1snv67wdds0p2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `analytics-exp-i18n.tiktok.com` | `tiktok.com` | subdomain | hagezi_normal |
| `d2fuc4clr7gvcn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2z51a9spn09cw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `appsflyer-events.vimeo.com` | `vimeo.com` | subdomain | hagezi_normal |
| `d1tizxwina1bjc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `server-side-tagging-alb-1532029273.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dse-collector-prod-759036150.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1m383qkjwdfx0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1i4rchxg0yau7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `zwbufziw6o4q92.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `rum.us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `client-analytics-ingress.apay.apple.com` | `apple.com` | subdomain | hagezi_normal |
| `ads-useast2a.tiktok.com` | `tiktok.com` | subdomain | hagezi_normal |
| `d2dkurdav21mkk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ad-report-587501361.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d39hdzmeufnl50.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d28u86vqawvw52.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d264dxqvolp03e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `growth-performance.revolut.com` | `revolut.com` | subdomain | hagezi_normal |
| `d2pdbggfzjbhzh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dataplane.rum.il-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `ec2-44-233-143-239.us-west-2.compute.amazonaws.com` | `amazonaws.com` | subdomain | adguard_popup_hosts |
| `d3iouejux1os58.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `matomo-coolmobility.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `d3glxtkdbno0so.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4425
- exact popular domain: 2
- subdomain of popular: 4423
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2116 |
| `amazonaws.com` | 943 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 132 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 65 |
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
| `wh-api-analytics.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `eu-ic3.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `newkste4a144.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `horus-prod-collector-ext-alb-864123751.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d32kwu6pkckni5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2bxqnokimz7h9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vn-adtech-prod-us-east-1-deployment.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2jycu2xjxmle1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `jpwinsup-mslog-plausible.japaneast.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `rog-telemetry-api-dndmh0bge9ggbqeq.canadacentral-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `ec2-44-192-106-88.compute-1.amazonaws.com` | `amazonaws.com` | subdomain | dandelion_antimalware |
| `d32bug9eb0g0bh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `filamentapp.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `alimentiumconnectwebapi.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_filter |
| `wezmgt-sentry-agw01-public-ip.westeurope.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `d3w0arvvki19jt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3qeaw5w9eu3lm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3cl0ipbob7kki.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adserver-pub1-272401888.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d276dyxkw9wo01.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1tru86qrby720.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1snv67wdds0p2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `analytics-exp-i18n.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `d2le8qewapxu2f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d36mpcpuzc4ztk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2fuc4clr7gvcn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `bup.bankofamerica.com` | `bankofamerica.com` | subdomain | hagezi_pro_plus |
| `d2z51a9spn09cw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `appsflyer-events.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro_plus |
| `d1tizxwina1bjc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `telem13.data.ea.com` | `ea.com` | subdomain | hagezi_pro_plus |
| `server-side-tagging-alb-1532029273.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `telemetry.connect.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dse-collector-prod-759036150.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `analyticssuitefrontend-pa.clients6.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `d1m383qkjwdfx0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1i4rchxg0yau7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `zwbufziw6o4q92.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `rum.us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `mtv-prod-ads-web.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1074
- exact popular domain: 0
- subdomain of popular: 1074
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `googleapis.com` | 449 |
| `amazonaws.com` | 398 |
| `cloudfront.net` | 181 |
| `azurewebsites.net` | 17 |
| `substack.com` | 8 |
| `zendesk.com` | 6 |
| `slack.com` | 5 |
| `azure.com` | 4 |
| `tumblr.com` | 2 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `sentry.io` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `nwastr.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `setupussser-9prwbpa9-be47hwyc.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5512572357-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `azure-storage-billing.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `8911600128-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dc44qjwal3p07.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `8821255308-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5922058654-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ec2-23-22-126-183.compute-1.amazonaws.com` | `amazonaws.com` | subdomain | dandelion_antimalware |
| `d4q1chv3fm4t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `tucker-group.slack.com` | `slack.com` | subdomain | hagezi_tif |
| `5211725145-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8862768766-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1idn6hhi7wb27.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `roundcubecpanelsericebucketamazonconfiguration.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `5321897232-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `yihb-und-ugf.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `9910255032-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `2261992.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `swiftrecruiters.slack.com` | `slack.com` | subdomain | hagezi_tif |
| `d28uhswspmvrhb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dcv2rnj2ograe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `5521648284-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1a22i0thf0hz4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `amaznroundcubeeconfiguration.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7393974552-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `99mexgnpoo2ozapj0x4l.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2fmogbhn5i8qg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3hg0xriyu9bjh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `stokson.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army |
| `6772222301-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5252966259-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d26hpdecvhwn5s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `8942976283-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ecgglass-arq.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `onespy-in-d.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `zzaalewsos6esyvatpsh13i0pr3f87.s3.eu-south-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `8862768766-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7393974552-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d32yelvf3fh72e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |

## ultimate

- Candidates: 5934
- exact popular domain: 2
- subdomain of popular: 5932
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2324 |
| `amazonaws.com` | 1516 |
| `googleapis.com` | 554 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 167 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 66 |
| `azure.com` | 65 |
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
| `nwastr.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `horus-prod-collector-ext-alb-864123751.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2bxqnokimz7h9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `odin-signals.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `d32bug9eb0g0bh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `setupussser-9prwbpa9-be47hwyc.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `adserver-pub1-272401888.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1tru86qrby720.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2le8qewapxu2f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `5512572357-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2fuc4clr7gvcn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `azure-storage-billing.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `8911600128-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `mtv-prod-ads-web.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d264dxqvolp03e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dataplane.rum.il-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `cld-robot-machine-logs-prd.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2pozfvrp52dk4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dc44qjwal3p07.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d2p8taqyjofgrq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `appkontrol.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3srxd2wvksmqd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3zd5ejbi4l9w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `adm-adops.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dct4jph3as9lp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `cdn.exp.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `idiagnostics.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `d1i1d9hx0883rq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1mib12jcgwmnv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dgyrizngtcfck.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `8821255308-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3dq75ilej3qlf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `mcs-va.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate |
| `rtb-us-ei5.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate |
| `sis-analytics-web-prod-eastus2-app.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `t17.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `5922058654-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d188m5xxcpvuue.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `adsense.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `vn-pdn-prod-us-east-1-media-metrics.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |

