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

- Candidates: 3969
- exact popular domain: 2
- subdomain of popular: 3967
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2018 |
| `amazonaws.com` | 879 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 60 |
| `mi.com` | 58 |
| `samsung.com` | 37 |
| `apple.com` | 36 |
| `tiktok.com` | 36 |
| `amazon.com` | 35 |
| `googleapis.com` | 34 |
| `google.com` | 30 |
| `linkedin.com` | 25 |
| `reddit.com` | 21 |
| `akamaized.net` | 19 |
| `fastly.net` | 17 |
| `azure.com` | 16 |
| `spotify.com` | 14 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `snowplowstgnlb-758150657.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `l4-logs-http-rum-pub-s1-6386d34262e59173.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `doo9gpa5xdov2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `rum8.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro |
| `rddiagnostics-g-ch-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `d38goz54x5g9rw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `prod-metrics-access360-1-808537014.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `ddvbjehruuj5y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3u8vuldqjolr7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dm0t14ck8pg86.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `otel-mobile.doordash.com` | `doordash.com` | subdomain | hagezi_pro |
| `l4-logs-http-rum-pub-s0-7d264be627ade923.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1zhmd1pxxxajf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d359wjs9dpy12d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d11w14257901lw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ta6d097emn2t.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `server.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `d1clmik8la8v65.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `analytics.google.com` | `google.com` | subdomain | hagezi_pro |
| `webpublic.substack.com` | `substack.com` | subdomain | hagezi_pro |
| `appsgrowthpromo-pa.clients6.google.com` | `google.com` | subdomain | hagezi_pro |
| `dkupaw9ae63a8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dnf06i4y06g13.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d6z72aalekwc3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1i11ea1m0er9t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d20pfv8rjbr1n6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `access-authority-2faa9bb814.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `web-ivcbrasil-pixel.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `matomo-analytics-alb-1789022024.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `vn-adtech-beta-us-east-1-content-metadata.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2fhjyz3dwdx87.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `track-na2.hubspot.com` | `hubspot.com` | subdomain | hagezi_pro |
| `matomo-prod-lb-226194608.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3i28n8laz9lyd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `news-app-events.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `rddiagnostics-g-de-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `dvb.pre.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d1om9znyumzhxf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `apiproxy-logging-s2-06119af85fbce900.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2taktuuo4oqx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7897
- exact popular domain: 2
- subdomain of popular: 7895
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2545 |
| `amazonaws.com` | 2075 |
| `googleapis.com` | 570 |
| `xiaomi.com` | 240 |
| `azure.com` | 234 |
| `azurewebsites.net` | 193 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 101 |
| `live.com` | 99 |
| `akamaized.net` | 83 |
| `google.com` | 75 |
| `amazon.com` | 73 |
| `mi.com` | 72 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `tiktok.com` | 51 |
| `facebook.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `dynatracepsg.americanexpress.com` | `americanexpress.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `083950260099-attachments.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `9452221371-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `a1294.w20.akamai.net` | `akamai.net` | subdomain | oisd_big, onehosts_xtra |
| `s3-file-logging-eu-komoot-ios.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `uhu506bb.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `secure-freewheel-mtgx-tv.akamaized.net` | `akamaized.net` | subdomain | onehosts_xtra |
| `wildcard-ads-new-1653986885.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | steven_black |
| `history.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `id.ansible.com` | `ansible.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `dzpcfnzjaq7lj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `atl-global.atlassian.com` | `atlassian.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `axm-telemetry.apple.com` | `apple.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `i0pb29c078nf65y96tc4.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `tracking-pe-sk.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `exitsplash.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, steven_black |
| `apiproxy-logging-s3-9b3ecee3f3b65520.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `track-visit.monday.com` | `monday.com` | subdomain | adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1qug1xf2dk5z6.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `d1j818d3wapogd.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `prod-pod7-dvc-telemetry-podlbalb-926562891.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `doh20prdapp01-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `1133032620-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7542679233-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3dn269ayoh5p6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `adlog.vivo.com` | `vivo.com` | subdomain | hagezi_ultimate |
| `3site-rss.s3-ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | adrules_china, onehosts_xtra |
| `d138am4hd4ke4y.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big |
| `loka-cdn.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `d3410ost8gg4o3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `msadsscale.microsoft.com` | `microsoft.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1vqm5k0hezeau.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `array503.prod.do.dsp.mp.microsoft.com` | `microsoft.com` | subdomain | onehosts_xtra |
| `pixel-lb-1846267185.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `book4timepublic.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d3ngt858zasqwf.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `pixel-static.spotify.com` | `spotify.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra, steven_black |
| `microsoftedgewelcome.microsoft.com` | `microsoft.com` | subdomain | onehosts_xtra |
| `5321141965-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d5o9dxn3unuqv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |

## family

- Candidates: 6145
- exact popular domain: 6
- subdomain of popular: 6139
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2795 |
| `amazonaws.com` | 1348 |
| `googleapis.com` | 499 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 139 |
| `microsoft.com` | 121 |
| `live.com` | 90 |
| `azure.com` | 70 |
| `fastly.net` | 67 |
| `mi.com` | 59 |
| `amazon.com` | 43 |
| `tiktok.com` | 43 |
| `google.com` | 41 |
| `apple.com` | 40 |
| `akamaized.net` | 38 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `hubspot.com` | 26 |
| `reddit.com` | 26 |
| `epicgames.com` | 20 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `l4-logs-http-rum-pub-s1-6386d34262e59173.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `6861693947-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `polaris-prod-webtag-123361413.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `9452221371-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `s3-file-logging-eu-komoot-ios.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3ivwsjpaz07p8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `uhu506bb.s3.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `appsgrowthpromo-pa.clients6.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `d1z6lwqfbmwp3q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d2fhjyz3dwdx87.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3io1nwn7moznt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `id.ansible.com` | `ansible.com` | subdomain | hagezi_pro_plus |
| `aws-ad-img.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ecsv2.roblox.com` | `roblox.com` | subdomain | hagezi_pro_plus |
| `atl-global.atlassian.com` | `atlassian.com` | subdomain | hagezi_pro_plus |
| `diz4z73aymwyp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d182p0mo6pnsdg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1qc76gneygidm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `axm-telemetry.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `drb7cr8wpxym5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `i0pb29c078nf65y96tc4.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `tracking-pe-sk.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `exitsplash.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `analytics16-normal-alisg.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `apiproxy-logging-s3-9b3ecee3f3b65520.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `rs.grafana.com` | `grafana.com` | subdomain | hagezi_pro_plus |
| `track-visit.monday.com` | `monday.com` | subdomain | hagezi_pro_plus |
| `d1j818d3wapogd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `prod-pod7-dvc-telemetry-podlbalb-926562891.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `1133032620-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `7542679233-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d2o5idwacg3gyw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adlog.vivo.com` | `vivo.com` | subdomain | hagezi_pro_plus |
| `web-security-reports.services.atlassian.com` | `atlassian.com` | subdomain | hagezi_pro_plus |
| `d138am4hd4ke4y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d235o221oswa6x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_nsfw |
| `d1jgl0ynvyddya.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `msadsscale.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d1vqm5k0hezeau.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1zfhhmz4n1jvq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3321
- exact popular domain: 0
- subdomain of popular: 3321
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1995 |
| `amazonaws.com` | 640 |
| `xiaomi.com` | 94 |
| `mi.com` | 49 |
| `azurewebsites.net` | 48 |
| `samsung.com` | 40 |
| `microsoft.com` | 35 |
| `tiktok.com` | 35 |
| `apple.com` | 21 |
| `newrelic.com` | 20 |
| `reddit.com` | 19 |
| `amazon.com` | 17 |
| `fastly.net` | 16 |
| `google.com` | 16 |
| `akamaized.net` | 15 |
| `azure.com` | 15 |
| `googleapis.com` | 9 |
| `spotify.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `snowplowstgnlb-758150657.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `l4-logs-http-rum-pub-s1-6386d34262e59173.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `doo9gpa5xdov2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d38goz54x5g9rw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `prod-metrics-access360-1-808537014.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `ddvbjehruuj5y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3u8vuldqjolr7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dm0t14ck8pg86.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `otel-mobile.doordash.com` | `doordash.com` | subdomain | hagezi_normal |
| `l4-logs-http-rum-pub-s0-7d264be627ade923.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1zhmd1pxxxajf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d359wjs9dpy12d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d11w14257901lw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1clmik8la8v65.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `analytics.google.com` | `google.com` | subdomain | hagezi_normal |
| `webpublic.substack.com` | `substack.com` | subdomain | hagezi_normal |
| `dkupaw9ae63a8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dnf06i4y06g13.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d6z72aalekwc3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1i11ea1m0er9t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d20pfv8rjbr1n6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `access-authority-2faa9bb814.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `web-ivcbrasil-pixel.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `matomo-analytics-alb-1789022024.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `vn-adtech-beta-us-east-1-content-metadata.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2fhjyz3dwdx87.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `track-na2.hubspot.com` | `hubspot.com` | subdomain | hagezi_normal |
| `matomo-prod-lb-226194608.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3i28n8laz9lyd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `rddiagnostics-g-de-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `apiproxy-logging-s2-06119af85fbce900.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2taktuuo4oqx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `goshare-fleet-ads.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dil4q0t0blrf8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `diz4z73aymwyp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d182p0mo6pnsdg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1qc76gneygidm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `axm-telemetry.apple.com` | `apple.com` | subdomain | hagezi_normal |
| `dmdigbrzjbmso.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `stack8-collector-1085492970.ap-southeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |

## pro

- Candidates: 4685
- exact popular domain: 2
- subdomain of popular: 4683
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2155 |
| `amazonaws.com` | 1107 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 129 |
| `microsoft.com` | 120 |
| `live.com` | 90 |
| `azure.com` | 67 |
| `mi.com` | 59 |
| `googleapis.com` | 49 |
| `tiktok.com` | 43 |
| `amazon.com` | 42 |
| `apple.com` | 38 |
| `google.com` | 38 |
| `akamaized.net` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `hubspot.com` | 26 |
| `reddit.com` | 25 |
| `fastly.net` | 22 |
| `epicgames.com` | 20 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `apac.zendesk.com` | `zendesk.com` | subdomain | hagezi_pro_plus |
| `l4-logs-http-rum-pub-s1-6386d34262e59173.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3pqayu4fds1ps.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `polaris-prod-webtag-123361413.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `s3-file-logging-eu-komoot-ios.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1zhmd1pxxxajf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `server.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `analytics.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `webpublic.substack.com` | `substack.com` | subdomain | hagezi_pro_plus |
| `appsgrowthpromo-pa.clients6.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `d6z72aalekwc3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1i11ea1m0er9t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `access-authority-2faa9bb814.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `web-ivcbrasil-pixel.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `matomo-analytics-alb-1789022024.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-us-east-1-content-metadata.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2fhjyz3dwdx87.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `track-na2.hubspot.com` | `hubspot.com` | subdomain | hagezi_pro_plus |
| `instrumentation-telemetry-intake.us5.datadoghq.com` | `datadoghq.com` | subdomain | hagezi_pro_plus |
| `id.ansible.com` | `ansible.com` | subdomain | hagezi_pro_plus |
| `aws-ad-img.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ecsv2.roblox.com` | `roblox.com` | subdomain | hagezi_pro_plus |
| `d2taktuuo4oqx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `atl-global.atlassian.com` | `atlassian.com` | subdomain | hagezi_pro_plus |
| `diz4z73aymwyp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d182p0mo6pnsdg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1qc76gneygidm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `axm-telemetry.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `dmdigbrzjbmso.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `tracking-pe-sk.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d2gt9oovykfp1z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adx-vpc-winners-843061244.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `exitsplash.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `analytics16-normal-alisg.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `dsh7ky7308k4b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `apiproxy-logging-s3-9b3ecee3f3b65520.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `pagead.l.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `analytic-lb-1qi9od8fmnpkr-350118861.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `rs.grafana.com` | `grafana.com` | subdomain | hagezi_pro_plus |
| `ana-collector-alb-us-iron-1456091674.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1196
- exact popular domain: 0
- subdomain of popular: 1196
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `amazonaws.com` | 513 |
| `googleapis.com` | 449 |
| `cloudfront.net` | 187 |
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
| `6861693947-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9452221371-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `uhu506bb.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `i0pb29c078nf65y96tc4.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `1133032620-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7542679233-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `book4timepublic.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `safe-recover.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5321141965-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8862768766-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7722292464-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5262297624-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6p3zgdti8ushle.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `visualcreates3.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `amzn-eivrbidcfv.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `9452029780-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7382084518-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ec2-23-22-126-183.compute-1.amazonaws.com` | `amazonaws.com` | subdomain | dandelion_antimalware |
| `8862998727-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3731p845gjiu3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `aamzn-lmrvubrjd.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `faxw2h5zu7ryftrljm2k.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `web3projects.substack.com` | `substack.com` | subdomain | hagezi_tif, ublock_badware |
| `d37zr0io1n6err.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army |
| `on8okjjom56cgjzj.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `21drwafratw4hl5ya92p.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `cloud-notifications.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `7343227267-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `yt6v7c0lqeshhm0.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `5372585531-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d147nolwbekx2b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d27qdop2sa027t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `verification-859274-418c73e5.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `webmail-revalidate795398384.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `9930514301-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6423109500-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5213955725-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `alimentiumconnectwebapi.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army, phishing_filter |
| `aamzn-amerburvs.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `homologacao-sisp.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |

## ultimate

- Candidates: 6232
- exact popular domain: 2
- subdomain of popular: 6230
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2355 |
| `amazonaws.com` | 1741 |
| `googleapis.com` | 554 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 168 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 67 |
| `azure.com` | 67 |
| `mi.com` | 61 |
| `akamaized.net` | 52 |
| `amazon.com` | 50 |
| `google.com` | 48 |
| `linkedin.com` | 47 |
| `tiktok.com` | 46 |
| `samsung.com` | 37 |
| `hubspot.com` | 29 |
| `fastly.net` | 26 |
| `reddit.com` | 26 |
| `epicgames.com` | 23 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `l4-logs-http-rum-pub-s1-6386d34262e59173.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `6861693947-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dynatracepsg.americanexpress.com` | `americanexpress.com` | subdomain | hagezi_ultimate |
| `polaris-prod-webtag-123361413.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `9452221371-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `s3-file-logging-eu-komoot-ios.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `uhu506bb.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `appsgrowthpromo-pa.clients6.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `d2fhjyz3dwdx87.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `history.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `id.ansible.com` | `ansible.com` | subdomain | hagezi_ultimate |
| `aws-ad-img.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `ecsv2.roblox.com` | `roblox.com` | subdomain | hagezi_ultimate |
| `dzpcfnzjaq7lj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `atl-global.atlassian.com` | `atlassian.com` | subdomain | hagezi_ultimate |
| `diz4z73aymwyp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d182p0mo6pnsdg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1qc76gneygidm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `axm-telemetry.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `i0pb29c078nf65y96tc4.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `tracking-pe-sk.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `exitsplash.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `analytics16-normal-alisg.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate |
| `apiproxy-logging-s3-9b3ecee3f3b65520.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `rs.grafana.com` | `grafana.com` | subdomain | hagezi_ultimate |
| `track-visit.monday.com` | `monday.com` | subdomain | hagezi_ultimate |
| `d1j818d3wapogd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `prod-pod7-dvc-telemetry-podlbalb-926562891.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `1133032620-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7542679233-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3dn269ayoh5p6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2o5idwacg3gyw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `adlog.vivo.com` | `vivo.com` | subdomain | hagezi_ultimate |
| `dualstack.prod-log-collection-api-lb-1759125937.ap-northeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `web-security-reports.services.atlassian.com` | `atlassian.com` | subdomain | hagezi_ultimate |
| `d138am4hd4ke4y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `loka-cdn.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `d1jgl0ynvyddya.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3410ost8gg4o3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `msadsscale.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |

