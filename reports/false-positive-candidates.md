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
| `amazonaws.com` | 703 |
| `xiaomi.com` | 210 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 62 |
| `mi.com` | 58 |
| `samsung.com` | 37 |
| `amazon.com` | 36 |
| `apple.com` | 36 |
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
| `d1bi6hxlc51jjw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `sentry-self-hosted-eu-prod-alb-665669229.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3tfz9q9zlwk84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `pub-algeriatenders.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `pgtus6-excel-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `telemetry.zoom.us` | `zoom.us` | subdomain | hagezi_pro |
| `d20je219bs8hnq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2nq35tel3ucuo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1lzoljld5a2bc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3mqyj199tigh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `cdnprojectagora.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `diodxcszlbmwk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3ugwbjwrb0qbd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1jcj9gy98l90g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `yab-adimages.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d37wv0jcbxps3l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `matomo-lb-1189108675.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d205jrj5h1616x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `z55gxbf0bb.execute-api.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `dzs55b7slwyx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `djnf6e5yyirys.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `track-webtr-1pbr1dom09z8t-1114103914.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `eu-office.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `d2gi7ultltnc2u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1j47wsepxe9u2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `parceldayr.tumblr.com` | `tumblr.com` | subdomain | phishing_filter |
| `mkttag.ebay.com` | `ebay.com` | subdomain | hagezi_pro |
| `0x00000000000.substack.com` | `substack.com` | subdomain | hagezi_pro |
| `xgapromomanager-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `d2fxbo429dllho.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `plitch-matomo.westeurope.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro |
| `vn-adtech-beta-us-east-1-ad-quality.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `ppc-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `snowplow-collector-413494835.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `mis.g.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `adfair-analytics-alb-648754391.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `nba2k26-telemetry-prod-elb-589225582.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3rr3d0n31t48m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3n4krap0yfivk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `iadworkbench.apple.com` | `apple.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7785
- exact popular domain: 2
- subdomain of popular: 7783
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2595 |
| `amazonaws.com` | 1919 |
| `googleapis.com` | 568 |
| `xiaomi.com` | 272 |
| `azure.com` | 232 |
| `azurewebsites.net` | 186 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 99 |
| `live.com` | 99 |
| `akamaized.net` | 90 |
| `google.com` | 76 |
| `mi.com` | 71 |
| `amazon.com` | 69 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 48 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `djnf6e5yyirys.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `track-webtr-1pbr1dom09z8t-1114103914.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `vivid-staging-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `parceldayr.tumblr.com` | `tumblr.com` | subdomain | oisd_big, phishing_filter |
| `mkttag.ebay.com` | `ebay.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `0x00000000000.substack.com` | `substack.com` | subdomain | hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, ublock_badware |
| `vn-adtech-beta-us-east-1-ad-quality.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `appkontrol.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `log.zoom.us` | `zoom.us` | subdomain | hagezi_ultimate, onehosts_xtra |
| `8862956835-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `banners.itunes.apple.com` | `apple.com` | subdomain | anti_ad_china |
| `d2mgfcwumuqvgo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `autolinkmaker.itunes.apple.com` | `apple.com` | subdomain | anti_ad_china, onehosts_xtra |
| `adx-vpc-winners-1237711951.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `pnq21prdapp01-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `8balwalz1i.execute-api.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `rddiagnostics-g-no-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `d2adpaynhf6x63.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `posthog.westeurope.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate |
| `d38xvr37kwwhcm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `onedscolprdeus04.eastus.cloudapp.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `d2eklqgy1klqeu.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `ad-config-server-alb-1568245422.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `fyrsbckgi-c.global.ssl.fastly.net` | `fastly.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `businessmedia.americanexpress.com` | `americanexpress.com` | subdomain | adrules_china, anti_ad_china |
| `sentry.pt.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d33pn8gtn0nu9p.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `yto23prdapp02-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `dj4odketdva9s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `pgtus4-excel-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `streams.bestbuy.com` | `bestbuy.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `dpena-fm-web-analytics.preview.developers.cloudflare.com` | `cloudflare.com` | subdomain | hagezi_ultimate |
| `d1b7aq9bn3uykv.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d30gt5larl1k8h.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, hagezi_ultimate |
| `dp64mxip2za0c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `ck-bt.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, urlhaus |
| `d1ugea0fewof2r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d32hwlnfiv2gyn.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `extranet.c3.bigdata-l7-trackservice.nbnpzmfyom.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `lp.americas.business.samsung.com` | `samsung.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra |

## family

- Candidates: 5896
- exact popular domain: 6
- subdomain of popular: 5890
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2742 |
| `amazonaws.com` | 1176 |
| `googleapis.com` | 496 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 137 |
| `microsoft.com` | 122 |
| `live.com` | 89 |
| `azure.com` | 68 |
| `fastly.net` | 65 |
| `mi.com` | 58 |
| `akamaized.net` | 47 |
| `amazon.com` | 41 |
| `tiktok.com` | 41 |
| `apple.com` | 40 |
| `google.com` | 40 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `epicgames.com` | 19 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `7931591024-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d3mqyj199tigh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1jcj9gy98l90g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `djnf6e5yyirys.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `track-webtr-1pbr1dom09z8t-1114103914.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dxkazp4h1leyi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `webtracking-azfun-stag.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `6381763435-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `parceldayr.tumblr.com` | `tumblr.com` | subdomain | phishing_filter |
| `mkttag.ebay.com` | `ebay.com` | subdomain | hagezi_pro_plus |
| `0x00000000000.substack.com` | `substack.com` | subdomain | hagezi_pro_plus, ublock_badware |
| `vn-adtech-beta-us-east-1-ad-quality.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `appkontrol.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `eventtracking.hubspot.com` | `hubspot.com` | subdomain | hagezi_pro_plus |
| `dzvdhp56mgzue.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `nitrous-analytics.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `log.zoom.us` | `zoom.us` | subdomain | hagezi_pro_plus |
| `8862956835-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `metrics-config.icloud.com` | `icloud.com` | subdomain | hagezi_pro_plus |
| `d8c5y8fq3znwi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dgpfyi4k88jfi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `c211-miner-573816966241.s3.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `adx-vpc-winners-1237711951.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dns13.quad9.net` | `quad9.net` | subdomain | hagezi_doh_vpn_bypass |
| `dvmdwmnyj3u4h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1f3mxcdh9d9m9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `beans.opensuse.org` | `opensuse.org` | subdomain | hagezi_pro_plus |
| `6842441133-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d3vbve16e4mwju.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `dhqbrvplips7x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1kfcch39h5g0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `rddiagnostics-g-no-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d13pxqgp3ixdbh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `usc-onenote-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `d2adpaynhf6x63.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_nsfw, hagezi_pro_plus |
| `posthog.westeurope.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `5372585531-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d32bug9eb0g0bh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `dns.cloudflare.com` | `cloudflare.com` | subdomain | hagezi_doh_vpn_bypass |
| `d2eklqgy1klqeu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |

## lite

- Candidates: 3214
- exact popular domain: 0
- subdomain of popular: 3214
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
| `apple.com` | 20 |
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
| `d1bi6hxlc51jjw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3tfz9q9zlwk84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `pub-algeriatenders.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `telemetry.zoom.us` | `zoom.us` | subdomain | hagezi_normal |
| `d20je219bs8hnq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2nq35tel3ucuo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1lzoljld5a2bc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3mqyj199tigh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `cdnprojectagora.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `diodxcszlbmwk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3ugwbjwrb0qbd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1jcj9gy98l90g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `yab-adimages.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d37wv0jcbxps3l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `matomo-lb-1189108675.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d205jrj5h1616x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dzs55b7slwyx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `djnf6e5yyirys.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `track-webtr-1pbr1dom09z8t-1114103914.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2gi7ultltnc2u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1j47wsepxe9u2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mkttag.ebay.com` | `ebay.com` | subdomain | hagezi_normal |
| `0x00000000000.substack.com` | `substack.com` | subdomain | hagezi_normal |
| `d2fxbo429dllho.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `plitch-matomo.westeurope.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_normal |
| `vn-adtech-beta-us-east-1-ad-quality.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `snowplow-collector-413494835.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `mis.g.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `adfair-analytics-alb-648754391.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `nba2k26-telemetry-prod-elb-589225582.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3rr3d0n31t48m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3n4krap0yfivk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `iad.apple.com` | `apple.com` | subdomain | hagezi_normal |
| `appkontrol.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2pxbld8wrqyrk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `eventtracking.hubspot.com` | `hubspot.com` | subdomain | hagezi_normal |
| `d1my7gmbyaxdyn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `tempo-client-metric-prod.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2jtzjb71xckmj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `nitrous-analytics.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |

## pro

- Candidates: 4475
- exact popular domain: 2
- subdomain of popular: 4473
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2128 |
| `amazonaws.com` | 943 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 129 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 65 |
| `mi.com` | 58 |
| `googleapis.com` | 50 |
| `akamaized.net` | 46 |
| `tiktok.com` | 41 |
| `amazon.com` | 40 |
| `apple.com` | 38 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `fastly.net` | 20 |
| `epicgames.com` | 19 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d1bi6hxlc51jjw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `sentry-self-hosted-eu-prod-alb-665669229.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3tfz9q9zlwk84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `pub-algeriatenders.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `pgtus6-excel-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `telemetry.zoom.us` | `zoom.us` | subdomain | hagezi_pro_plus |
| `d20je219bs8hnq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `vmss-clarity-ingest-eus-b.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `d2nq35tel3ucuo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1lzoljld5a2bc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3mqyj199tigh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `gtm-yccus-alb-580386940.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `cdnprojectagora.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `diodxcszlbmwk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `k8s-sentry-sentry-1f62735a4f-85067121.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3ugwbjwrb0qbd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1jcj9gy98l90g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `yab-adimages.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d37wv0jcbxps3l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `matomo-lb-1189108675.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d205jrj5h1616x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `z55gxbf0bb.execute-api.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `dzs55b7slwyx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `djnf6e5yyirys.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `track-webtr-1pbr1dom09z8t-1114103914.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `webtracking-azfun-stag.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `eu-office.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `prod-public-crm-tracking-alb-1499219140.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2gi7ultltnc2u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1j47wsepxe9u2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `parceldayr.tumblr.com` | `tumblr.com` | subdomain | phishing_filter |
| `mkttag.ebay.com` | `ebay.com` | subdomain | hagezi_pro_plus |
| `adsense.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `0x00000000000.substack.com` | `substack.com` | subdomain | hagezi_pro_plus |
| `xgapromomanager-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d2fxbo429dllho.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `plitch-matomo.westeurope.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-us-east-1-ad-quality.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ppc-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `snowplow-collector-413494835.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 2266
- exact popular domain: 0
- subdomain of popular: 2266
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1389 |
| `googleapis.com` | 446 |
| `amazonaws.com` | 384 |
| `azurewebsites.net` | 17 |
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
| `7931591024-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3mqyj199tigh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1jcj9gy98l90g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `6381763435-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `parceldayr.tumblr.com` | `tumblr.com` | subdomain | phishing_filter |
| `0x00000000000.substack.com` | `substack.com` | subdomain | hagezi_tif, ublock_badware |
| `8862956835-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2mgfcwumuqvgo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `c211-miner-573816966241.s3.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `dvmdwmnyj3u4h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `6842441133-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1kfcch39h5g0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d13pxqgp3ixdbh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `5372585531-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d32bug9eb0g0bh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2eklqgy1klqeu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `6112591191-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3eub2e21dc6h0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `7393974552-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1b7aq9bn3uykv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2byenqwec055q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `ck-bt.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `dgpp7fq3iorb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1a22i0thf0hz4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1eyw3m16hfg9c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `5213369996-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `supportar24.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d3oy68whu51rnt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `5020094113-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1h70pym3.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `6762330791-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d28k9nkt2spnp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1yh10k4hi0fgx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1ufypj1puynuf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dbfu2bd09j3ln.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `vs7logn-4q2f6u4mexz8.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6792974145-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7722292464-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `di028lywwye7s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `9451975926-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 6119
- exact popular domain: 2
- subdomain of popular: 6117
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2403 |
| `amazonaws.com` | 1583 |
| `googleapis.com` | 552 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 163 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 65 |
| `azure.com` | 65 |
| `akamaized.net` | 60 |
| `mi.com` | 60 |
| `google.com` | 48 |
| `amazon.com` | 47 |
| `linkedin.com` | 47 |
| `tiktok.com` | 43 |
| `samsung.com` | 37 |
| `hubspot.com` | 26 |
| `reddit.com` | 26 |
| `fastly.net` | 25 |
| `facebook.com` | 21 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `7931591024-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3mqyj199tigh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d1jcj9gy98l90g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `113vod-adaptive.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `djnf6e5yyirys.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `track-webtr-1pbr1dom09z8t-1114103914.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `webtracking-azfun-stag.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `vivid-staging-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `6381763435-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `parceldayr.tumblr.com` | `tumblr.com` | subdomain | phishing_filter |
| `mkttag.ebay.com` | `ebay.com` | subdomain | hagezi_ultimate |
| `0x00000000000.substack.com` | `substack.com` | subdomain | hagezi_tif, hagezi_ultimate, ublock_badware |
| `vn-adtech-beta-us-east-1-ad-quality.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `iphonesubmissions.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `appkontrol.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `eventtracking.hubspot.com` | `hubspot.com` | subdomain | hagezi_ultimate |
| `dzvdhp56mgzue.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `nitrous-analytics.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `log.zoom.us` | `zoom.us` | subdomain | hagezi_ultimate |
| `8862956835-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `metrics-config.icloud.com` | `icloud.com` | subdomain | hagezi_ultimate |
| `d8c5y8fq3znwi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2mgfcwumuqvgo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `c211-miner-573816966241.s3.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `adx-vpc-winners-1237711951.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dvmdwmnyj3u4h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `beans.opensuse.org` | `opensuse.org` | subdomain | hagezi_ultimate |
| `6842441133-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dhqbrvplips7x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `zoomphvisualdatacollector.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d1kfcch39h5g0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `rddiagnostics-g-no-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `d13pxqgp3ixdbh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `usc-onenote-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `d2adpaynhf6x63.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `posthog.westeurope.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate |
| `5372585531-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d32bug9eb0g0bh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d38xvr37kwwhcm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `mssdk-sg.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate |

