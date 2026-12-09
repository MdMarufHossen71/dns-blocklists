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

- Candidates: 3759
- exact popular domain: 2
- subdomain of popular: 3757
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2003 |
| `amazonaws.com` | 689 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 62 |
| `mi.com` | 57 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 36 |
| `googleapis.com` | 35 |
| `amazon.com` | 34 |
| `google.com` | 29 |
| `akamaized.net` | 25 |
| `linkedin.com` | 25 |
| `reddit.com` | 21 |
| `azure.com` | 17 |
| `fastly.net` | 15 |
| `spotify.com` | 13 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `dlxk2dj1h3e83.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2fnnovf9qvlf2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2qhuw8qcxnldj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `appsflyer-events.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro |
| `d1h2plpxnhapt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2p6p61as37cfr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d29mvmlv0uf9l3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2kd9y1bp4zc6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `rnymohjs.telemetry.connect.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `w.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d2q52i8yx3j68p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2k7gvkt8o1fo8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `msadsscale.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `d34rdvn2ky3gnm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3p0gayswgyxdw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `matomo-alb-mdbooking-prod-1710350398.il-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `octoberfp.eastus.cloudapp.azure.com` | `azure.com` | subdomain | urlhaus |
| `d39yds8oe4n4jq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2mqdhonc9glku.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `prod-sentry-eu-38219215.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1tjcziy9n8hnk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `horus-prod-collector-ext-alb-864123751.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d8dkar87wogoy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `apiproxy-log-nlb-d0872ab45f5e09a4.elb.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dfmpe7igjx4jo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `video.kts.g.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `dv0uonokej56p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ads.telegram.org` | `telegram.org` | subdomain | hagezi_pro |
| `d3oq85vya4e39p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `k8s-sentry-sentryng-d1c2f382ab-469c34471d99b548.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `telemetry.vercel.com` | `vercel.com` | subdomain | hagezi_pro |
| `d1kzm6rtbvkdln.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `datatimes.centralus.cloudapp.azure.com` | `azure.com` | subdomain | urlhaus |
| `pgtbr1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `d24502rd02eo9t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `idmb-api.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `unagi-cn.amazon.com` | `amazon.com` | subdomain | hagezi_pro |
| `ana-collector-alb-us-iron-1002573089.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `speee-ad.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro |
| `d31y1abh02y2oj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7595
- exact popular domain: 2
- subdomain of popular: 7593
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2526 |
| `amazonaws.com` | 1843 |
| `googleapis.com` | 570 |
| `xiaomi.com` | 240 |
| `azure.com` | 231 |
| `azurewebsites.net` | 183 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 100 |
| `live.com` | 99 |
| `akamaized.net` | 89 |
| `google.com` | 76 |
| `amazon.com` | 70 |
| `mi.com` | 70 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2qhuw8qcxnldj.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `metrics.roblox.com` | `roblox.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra, steven_black |
| `median-spread-pct-last-bid-ask-spread-pct-30-43.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `k8s-sentry-sentryng-d1c2f382ab-469c34471d99b548.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d24502rd02eo9t.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `newkste5067e.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2uaktjl22qvg4.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `ads-v.reddit.com` | `reddit.com` | subdomain | hagezi_ultimate |
| `extranet.ap-south-1.miui-l7-feedback.gualne84bg.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d2werg7o2mztut.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1zxg9iar5y3ur.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate |
| `d3ktcnc1w6pd1f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `doubleclickbidmanager.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d2cgumzzqhgmdu.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, steven_black |
| `uconnect-alb-greylabel-1511792371.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `prod-analytics-23342600.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dupcczkfziyd3.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `fr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `d2pf0ys5xus6n.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `dk8eo0z6o04k7.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `d2nx6ydw3e5y5d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d108nnfn2eigw4.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `rum13.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate |
| `d1b82hscw3e9o2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `iad01prdapp02-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `wapp-gtm-server-tagging.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d3cynajatn2qbc.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `bsp.sasdc.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d2fbvay81k4ji3.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `collect-prd-alb-539115803.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `5211725145-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `snowplow-collector-ecs-lb-753077206.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `outlokmailng.netlify.com` | `netlify.com` | subdomain | oisd_big |
| `global-check-itbusiness.azurewebsites.net` | `azurewebsites.net` | subdomain | oisd_big, onehosts_xtra |
| `hk2sch130021142.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `d5onopbfw009h.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `kiybdhzql-g.global.ssl.fastly.net` | `fastly.net` | subdomain | onehosts_xtra |
| `8621597056-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `newsharecounts.s3-us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `8883105605-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |

## family

- Candidates: 5837
- exact popular domain: 6
- subdomain of popular: 5831
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2734 |
| `amazonaws.com` | 1164 |
| `googleapis.com` | 497 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 136 |
| `microsoft.com` | 122 |
| `live.com` | 89 |
| `azure.com` | 67 |
| `fastly.net` | 66 |
| `mi.com` | 58 |
| `akamaized.net` | 46 |
| `tiktok.com` | 42 |
| `apple.com` | 41 |
| `amazon.com` | 40 |
| `google.com` | 40 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `hubspot.com` | 18 |
| `epicgames.com` | 15 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2qhuw8qcxnldj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d29mvmlv0uf9l3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `metrics.roblox.com` | `roblox.com` | subdomain | hagezi_pro_plus |
| `median-spread-pct-last-bid-ask-spread-pct-30-43.s3.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `filamentapp.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `apiproxy-log-nlb-d0872ab45f5e09a4.elb.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `video.kts.g.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `brightdata-app-production-app-bucket.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_doh_vpn_bypass, hagezi_pro_plus |
| `k8s-sentry-sentryng-d1c2f382ab-469c34471d99b548.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `telemetry.vercel.com` | `vercel.com` | subdomain | hagezi_pro_plus |
| `d24502rd02eo9t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `6772270547-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `crashlytics2.l.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `d2uaktjl22qvg4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d37gkjq2k8g5ks.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d36eci12znttta.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `ads-v.reddit.com` | `reddit.com` | subdomain | hagezi_pro_plus |
| `d10vy5gom1ed53.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `extranet.ap-south-1.miui-l7-feedback.gualne84bg.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `dns1.nextdns.io` | `nextdns.io` | subdomain | hagezi_doh_vpn_bypass |
| `d2werg7o2mztut.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1zxg9iar5y3ur.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3ktcnc1w6pd1f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2sp5g360gsxjh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2cgumzzqhgmdu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `shagmag-media-2.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | steven_black_porn |
| `uconnect-alb-greylabel-1511792371.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `alexa-hybrid-interaction-log-config-prod-na.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `prod-analytics-23342600.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dupcczkfziyd3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `fr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `d2pf0ys5xus6n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2nx6ydw3e5y5d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d108nnfn2eigw4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `rum13.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro_plus |
| `d1fhe58q16i3z8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `8862998727-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `6372023779-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `gemiad.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1b82hscw3e9o2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3201
- exact popular domain: 0
- subdomain of popular: 3201
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1987 |
| `amazonaws.com` | 579 |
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
| `dlxk2dj1h3e83.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2fnnovf9qvlf2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2qhuw8qcxnldj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `appsflyer-events.vimeo.com` | `vimeo.com` | subdomain | hagezi_normal |
| `d1h2plpxnhapt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2p6p61as37cfr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d29mvmlv0uf9l3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2kd9y1bp4zc6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2q52i8yx3j68p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `beacon-1.newrelic.com` | `newrelic.com` | subdomain | hagezi_normal |
| `d2k7gvkt8o1fo8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `msadsscale.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `d34rdvn2ky3gnm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3p0gayswgyxdw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `matomo-alb-mdbooking-prod-1710350398.il-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `mobile-collector-origin-nrlb.newrelic.com` | `newrelic.com` | subdomain | hagezi_normal |
| `d39yds8oe4n4jq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2mqdhonc9glku.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1tjcziy9n8hnk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `horus-prod-collector-ext-alb-864123751.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d8dkar87wogoy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `apiproxy-log-nlb-d0872ab45f5e09a4.elb.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dfmpe7igjx4jo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `video.kts.g.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `dv0uonokej56p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3oq85vya4e39p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `telemetry.vercel.com` | `vercel.com` | subdomain | hagezi_normal |
| `d1kzm6rtbvkdln.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d24502rd02eo9t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ana-collector-alb-us-iron-1002573089.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `speee-ad.akamaized.net` | `akamaized.net` | subdomain | hagezi_normal |
| `d31y1abh02y2oj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dqvpww3nzoeeq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dzt3uyxd69um2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2uaktjl22qvg4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2x19ia47o8gwm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `posthog-prod-1794118647.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d10vy5gom1ed53.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dgxwdt4z5fqs6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `log-gateway.zoom.us` | `zoom.us` | subdomain | hagezi_normal |

## pro

- Candidates: 4410
- exact popular domain: 2
- subdomain of popular: 4408
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2121 |
| `amazonaws.com` | 926 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 128 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 64 |
| `mi.com` | 58 |
| `googleapis.com` | 49 |
| `akamaized.net` | 45 |
| `tiktok.com` | 42 |
| `amazon.com` | 39 |
| `apple.com` | 39 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `fastly.net` | 21 |
| `hubspot.com` | 18 |
| `epicgames.com` | 15 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `dlxk2dj1h3e83.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2fnnovf9qvlf2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2qhuw8qcxnldj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `appsflyer-events.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro_plus |
| `d1h2plpxnhapt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2p6p61as37cfr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d29mvmlv0uf9l3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `metrics.roblox.com` | `roblox.com` | subdomain | hagezi_pro_plus |
| `d2kd9y1bp4zc6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `jmt17.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `sgtm-se-prod-tagging.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `w.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d2q52i8yx3j68p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2k7gvkt8o1fo8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `pi.reddit.com` | `reddit.com` | subdomain | hagezi_pro_plus |
| `msadsscale.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d34rdvn2ky3gnm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3p0gayswgyxdw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `matomo-alb-mdbooking-prod-1710350398.il-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `mtv-prod-ads-web.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `octoberfp.eastus.cloudapp.azure.com` | `azure.com` | subdomain | urlhaus |
| `d39yds8oe4n4jq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `filamentapp.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `elq.ansible.com` | `ansible.com` | subdomain | hagezi_pro_plus |
| `d2mqdhonc9glku.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `prod-sentry-eu-38219215.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1tjcziy9n8hnk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `horus-prod-collector-ext-alb-864123751.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d8dkar87wogoy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `apiproxy-log-nlb-d0872ab45f5e09a4.elb.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dfmpe7igjx4jo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `swtc-gtm-serverside-tagging.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `video.kts.g.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `dv0uonokej56p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `eu-r-mobile.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `ads.telegram.org` | `telegram.org` | subdomain | hagezi_pro_plus |
| `d3oq85vya4e39p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `brightdata-app-production-app-bucket.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `k8s-sentry-sentryng-d1c2f382ab-469c34471d99b548.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `telemetry.vercel.com` | `vercel.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1051
- exact popular domain: 0
- subdomain of popular: 1051
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `googleapis.com` | 448 |
| `amazonaws.com` | 379 |
| `cloudfront.net` | 178 |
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
| `median-spread-pct-last-bid-ask-spread-pct-30-43.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6772270547-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `newkste5067e.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `8862998727-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6372023779-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5211725145-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8621597056-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8883105605-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1133078510-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `us-east-1-a389479491a2281b.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `8882855971-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6551794246-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `steelseries.zendesk.com` | `zendesk.com` | subdomain | urlhaus |
| `ybp7htvw3nhxrkaq7eae.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `9452281870-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ebae9qsf.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `perm-check-1779499979-557cf67fef.s3-website.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `publicationgroup.substack.com` | `substack.com` | subdomain | hagezi_tif, ublock_badware |
| `0047cd6732994817bd3fe4e681358802.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d2929oevhbuf3l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `7971614317-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `4960230184-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `data-webwatcherdata-alb-1451089636.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, stalkerware |
| `8133787747-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `waws-prod-blu-247-e7b3.eastus.cloudapp.azure.com` | `azure.com` | subdomain | stalkerware |
| `0e37e6ed-727f-469f-8fd4-4e262b9cdc59.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `5342204748-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `bundleadmin.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army, phishing_filter |
| `x6b3i277wr79spj.s3-website-us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6772222301-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `sdo6caaca3d-us-east-2.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `email-verlification-notice-129181-4f5bb5c0.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7922037564-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `k8stz3zcq3wsjf1mnrim.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d2khucrcrpjgvs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `5732762143-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6852341108-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6120009538-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `webmail-revalidate795398384.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `5732762143-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 5913
- exact popular domain: 2
- subdomain of popular: 5911
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2322 |
| `amazonaws.com` | 1508 |
| `googleapis.com` | 554 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 159 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 66 |
| `azure.com` | 64 |
| `akamaized.net` | 59 |
| `mi.com` | 59 |
| `google.com` | 48 |
| `amazon.com` | 47 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `fastly.net` | 26 |
| `hubspot.com` | 26 |
| `reddit.com` | 26 |
| `facebook.com` | 21 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2qhuw8qcxnldj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `prod-mail-tracking-app-service.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d29mvmlv0uf9l3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `metrics.roblox.com` | `roblox.com` | subdomain | hagezi_ultimate |
| `median-spread-pct-last-bid-ask-spread-pct-30-43.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `filamentapp.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `wt-tracking-aws-si-889967107.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `apiproxy-log-nlb-d0872ab45f5e09a4.elb.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `video.kts.g.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `brightdata-app-production-app-bucket.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `k8s-sentry-sentryng-d1c2f382ab-469c34471d99b548.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `telemetry.vercel.com` | `vercel.com` | subdomain | hagezi_ultimate |
| `d24502rd02eo9t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `6772270547-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `newkste5067e.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `crashlytics2.l.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `d2uaktjl22qvg4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ads-v.reddit.com` | `reddit.com` | subdomain | hagezi_ultimate |
| `d10vy5gom1ed53.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `extranet.ap-south-1.miui-l7-feedback.gualne84bg.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d2werg7o2mztut.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1zxg9iar5y3ur.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3ktcnc1w6pd1f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `rtb-us-south.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate |
| `doubleclickbidmanager.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d2sp5g360gsxjh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2cgumzzqhgmdu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `uconnect-alb-greylabel-1511792371.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `alexa-hybrid-interaction-log-config-prod-na.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `prod-analytics-23342600.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dupcczkfziyd3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `fr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `d2pf0ys5xus6n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2nx6ydw3e5y5d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d108nnfn2eigw4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `rum13.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate |
| `8862998727-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6372023779-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `gemiad.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1b82hscw3e9o2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |

