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

- Candidates: 4004
- exact popular domain: 2
- subdomain of popular: 4002
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2022 |
| `amazonaws.com` | 907 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 61 |
| `mi.com` | 58 |
| `samsung.com` | 37 |
| `apple.com` | 36 |
| `tiktok.com` | 36 |
| `amazon.com` | 35 |
| `googleapis.com` | 34 |
| `google.com` | 29 |
| `linkedin.com` | 25 |
| `reddit.com` | 21 |
| `akamaized.net` | 20 |
| `azure.com` | 16 |
| `fastly.net` | 16 |
| `spotify.com` | 15 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `client-telemetry.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d12e9f83wyj0ww.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `pagead-tpc.l.google.com` | `google.com` | subdomain | hagezi_pro |
| `d2klx87bgzngce.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d31h09ditj91uf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dy5t1b0a29j1v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `news-events.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `d13jhr4vol1304.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `iadmoo.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `safe-recover.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dfgftt4ecf1of.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1r90st78epsag.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2p3zdq8vjvnxd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `bigduckgames.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d4ax0r5detcsu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `h4jfqeuvx9i3vez.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `dk45agakx3yfl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1t9uctetvi0tu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `rddiagnostics-g-eu-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `d2e5x3k1s6dpd4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1xfq2052q7thw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2jgp81mjwggyr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `nd5trgc2rdcy.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `alb-eks-sentry-public-1025730874.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `mcs-ttp2.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro |
| `k8s-default-tracking-12d92acef5-947069874.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `internal-analytics-na-us-e1-1-prod-894632035.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dlrioxg1637dk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1now6cui1se29.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2m94lbnm5w6s8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `yab-adimages.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `sp-prod-collector-lb-454407715.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d33vskbmxds8k1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1g4493j0tcwvt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `controller.india.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `ecommstats.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3uvwl4wtkgzo1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `webpublic.substack.com` | `substack.com` | subdomain | hagezi_pro |
| `d23rx8p5l6yry7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1yh10k4hi0fgx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 8087
- exact popular domain: 2
- subdomain of popular: 8085
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2578 |
| `amazonaws.com` | 2221 |
| `googleapis.com` | 570 |
| `xiaomi.com` | 240 |
| `azure.com` | 236 |
| `azurewebsites.net` | 195 |
| `microsoft.com` | 177 |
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
| `tiktok.com` | 52 |
| `facebook.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `digitwthlabs-qn40suvs-2cc55ye5.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `lensflare.vimeo.com` | `vimeo.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `bigduckgames.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `d4ax0r5detcsu.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `dk45agakx3yfl.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big |
| `nd5trgc2rdcy.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big, urlhaus |
| `d1g4493j0tcwvt.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `controller.india.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `bbe2-logger-prod1-119726381.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `ecommstats.s3.amazonaws.com` | `amazonaws.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, steven_black |
| `d23rx8p5l6yry7.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `gvx01prdapp01-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `d30y0swoxkbnsm.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `d1zvjxpgjx3irs.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `6020071615-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `mars-logging-dev-dp2-423932848491.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `vortex-win-sandbox.data.microsoft.com` | `microsoft.com` | subdomain | anti_ad_china, hagezi_ultimate |
| `vssris8yu8f2lyxenfoxeacjm26fun.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `sgp-ads-heytapmobi-pubgw-819691514.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `hk2sch130021264.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `lo43240320.tumblr.com` | `tumblr.com` | subdomain | oisd_big |
| `media.pre.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d1gzewjq6luteh.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `ieonline.microsoft.com` | `microsoft.com` | subdomain | anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `fpt.dfp.microsoft.com` | `microsoft.com` | subdomain | onehosts_xtra |
| `clientstats1-dummy-server-lb-398743415.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `t17.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d3i28n8laz9lyd.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1b240xv9h0q8y.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `hk2sch130020723.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `tag-front-109618467.sa-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `tk.d.mi.com` | `mi.com` | subdomain | adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra |
| `663831524380-files-log-eu-central-1.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `device-provisioning.googleapis.com` | `googleapis.com` | subdomain | adrules_china, onehosts_xtra |
| `cloudprofiler.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `tb.pipe.aria.microsoft.com` | `microsoft.com` | subdomain | onehosts_xtra |
| `d3f068fvt45f1f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `ad-network-click-sg-688545960.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2sffavqvyl9dp.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d32e4p2yfip7hy.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |

## family

- Candidates: 6234
- exact popular domain: 6
- subdomain of popular: 6228
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2813 |
| `amazonaws.com` | 1402 |
| `googleapis.com` | 499 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 145 |
| `microsoft.com` | 121 |
| `live.com` | 90 |
| `azure.com` | 71 |
| `fastly.net` | 66 |
| `mi.com` | 58 |
| `tiktok.com` | 44 |
| `amazon.com` | 43 |
| `apple.com` | 40 |
| `google.com` | 40 |
| `akamaized.net` | 39 |
| `samsung.com` | 38 |
| `linkedin.com` | 35 |
| `hubspot.com` | 29 |
| `reddit.com` | 26 |
| `epicgames.com` | 19 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2klx87bgzngce.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dfgftt4ecf1of.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `lensflare.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro_plus |
| `bigduckgames.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d4ax0r5detcsu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dk45agakx3yfl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1t9uctetvi0tu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2e5x3k1s6dpd4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `nd5trgc2rdcy.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `gtm-yccus-alb-580386940.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `mcs-ttp2.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `dfrv5adev0nhy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_gambling_mini |
| `d2f4xhyurl5mf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d1g4493j0tcwvt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `controller.india.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `ecommstats.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d23rx8p5l6yry7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `tracking-project.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1zvjxpgjx3irs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3dq75ilej3qlf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `6020071615-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d686t2bj5h7p3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `ads.twitter.com` | `twitter.com` | subdomain | peter_lowe |
| `vortex-win-sandbox.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `vssris8yu8f2lyxenfoxeacjm26fun.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `sgp-ads-heytapmobi-pubgw-819691514.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `1182192192-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `media.pre.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `ads-banner.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ieonline.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `drc85e1p8coko.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `clientstats1-dummy-server-lb-398743415.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `t17.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d3i28n8laz9lyd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1b240xv9h0q8y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `tag-front-109618467.sa-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `tk.d.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `gtm-dstv-tagging-server.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d3b9r7dophr95v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |

## lite

- Candidates: 3427
- exact popular domain: 0
- subdomain of popular: 3427
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1998 |
| `amazonaws.com` | 659 |
| `xiaomi.com` | 157 |
| `mi.com` | 54 |
| `azurewebsites.net` | 49 |
| `microsoft.com` | 48 |
| `samsung.com` | 40 |
| `tiktok.com` | 35 |
| `apple.com` | 21 |
| `newrelic.com` | 20 |
| `reddit.com` | 19 |
| `amazon.com` | 18 |
| `akamaized.net` | 16 |
| `fastly.net` | 16 |
| `google.com` | 16 |
| `azure.com` | 14 |
| `spotify.com` | 10 |
| `googleapis.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d12e9f83wyj0ww.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `pagead-tpc.l.google.com` | `google.com` | subdomain | hagezi_normal |
| `d2klx87bgzngce.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d31h09ditj91uf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dy5t1b0a29j1v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d13jhr4vol1304.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `iadmoo.apple.com` | `apple.com` | subdomain | hagezi_normal |
| `safe-recover.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dfgftt4ecf1of.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1r90st78epsag.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2p3zdq8vjvnxd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `bigduckgames.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d4ax0r5detcsu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dk45agakx3yfl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1t9uctetvi0tu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `rddiagnostics-g-eu-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `d2e5x3k1s6dpd4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1xfq2052q7thw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2jgp81mjwggyr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mcs-ttp2.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_normal |
| `k8s-default-tracking-12d92acef5-947069874.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `internal-analytics-na-us-e1-1-prod-894632035.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dlrioxg1637dk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1now6cui1se29.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2m94lbnm5w6s8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `yab-adimages.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `sp-prod-collector-lb-454407715.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d33vskbmxds8k1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1g4493j0tcwvt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `controller.india.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `ecommstats.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3uvwl4wtkgzo1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `webpublic.substack.com` | `substack.com` | subdomain | hagezi_normal |
| `d23rx8p5l6yry7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1yh10k4hi0fgx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dc.di.atlas.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `tracking-project.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dx6uy6q3udhkj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1zvjxpgjx3irs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4764
- exact popular domain: 2
- subdomain of popular: 4762
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2173 |
| `amazonaws.com` | 1150 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 136 |
| `microsoft.com` | 120 |
| `live.com` | 90 |
| `azure.com` | 68 |
| `mi.com` | 58 |
| `googleapis.com` | 49 |
| `tiktok.com` | 44 |
| `amazon.com` | 42 |
| `akamaized.net` | 38 |
| `apple.com` | 38 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 35 |
| `hubspot.com` | 29 |
| `reddit.com` | 25 |
| `fastly.net` | 21 |
| `epicgames.com` | 19 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d12e9f83wyj0ww.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2klx87bgzngce.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `iadmoo.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `dfgftt4ecf1of.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `lensflare.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro_plus |
| `bigduckgames.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d4ax0r5detcsu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dk45agakx3yfl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1t9uctetvi0tu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `rddiagnostics-g-eu-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d2e5x3k1s6dpd4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1xfq2052q7thw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `nd5trgc2rdcy.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `gtm-yccus-alb-580386940.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `mcs-ttp2.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `d2m94lbnm5w6s8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d33vskbmxds8k1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1g4493j0tcwvt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `controller.india.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `ecommstats.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3uvwl4wtkgzo1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d23rx8p5l6yry7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1yh10k4hi0fgx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dc.di.atlas.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `tracking-project.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `exceptions-ap1.hubspot.com` | `hubspot.com` | subdomain | hagezi_pro_plus |
| `d1zvjxpgjx3irs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dmg0877nfcvqj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d34qb8suadcc4g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adtago.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3dq75ilej3qlf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1boik8k1ctool.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2dxy39sqorbhv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vortex-win-sandbox.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `vssris8yu8f2lyxenfoxeacjm26fun.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `sgp-ads-heytapmobi-pubgw-819691514.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2uyi99y1mkn17.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `frc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `d2tycn7nnoiglw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1343
- exact popular domain: 0
- subdomain of popular: 1343
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `amazonaws.com` | 641 |
| `googleapis.com` | 449 |
| `cloudfront.net` | 208 |
| `azurewebsites.net` | 16 |
| `substack.com` | 8 |
| `zendesk.com` | 6 |
| `slack.com` | 5 |
| `azure.com` | 4 |
| `tumblr.com` | 2 |
| `auth0.com` | 1 |
| `gstatic.com` | 1 |
| `monday.com` | 1 |
| `sentry.io` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `digitwthlabs-qn40suvs-2cc55ye5.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `nd5trgc2rdcy.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `6020071615-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1182192192-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3f068fvt45f1f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `tajgx3wulxxhf14lzhqu.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `mcwl3p5gbc30v3.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `8992624095-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d7jy4scahojcu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `5273077702-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `jahus882nb44s-99dk7snbvd1jdh-772772hhwjjedbhhgc.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `yfhh8eh98u93y67e88hd8e9u7yuw8jhd7hhhu8jd9idhtgd536722huu9y2.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `1182121720-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1gjihyi48s3g8.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `yt6v7c0lqeshhm0.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `5732762143-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `4660389650-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `amzn-aurbvviojo.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dgu9g3a2kzqx2.cloudfront.net` | `cloudfront.net` | subdomain | dandelion_antimalware, hagezi_tif |
| `on8okjjom56cgjzj.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d1ismqgtp337lz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `book4timepublic.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `sharepontdoc.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `1231551462-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5222837149-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3qx7quq68rdce.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `amzn-s-jlrgudvijf.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `ec2-44-243-189-40.us-west-2.compute.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `boy-project-listen-campaign-whatever.s3.us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2khucrcrpjgvs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `bee-apps.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d28uhswspmvrhb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `reg-reg.s3-website.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5532573294-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `m6b46790.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `teamproject.substack.com` | `substack.com` | subdomain | hagezi_tif, ublock_badware |
| `public-redirect-1762446342528308100.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `w2s0ltjzgmlz.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `xayekpy2mf5mfxw.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `8272171760-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 6412
- exact popular domain: 2
- subdomain of popular: 6410
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2387 |
| `amazonaws.com` | 1877 |
| `googleapis.com` | 554 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 170 |
| `microsoft.com` | 95 |
| `live.com` | 93 |
| `azure.com` | 69 |
| `apple.com` | 67 |
| `mi.com` | 61 |
| `akamaized.net` | 53 |
| `amazon.com` | 50 |
| `google.com` | 48 |
| `linkedin.com` | 48 |
| `tiktok.com` | 47 |
| `samsung.com` | 37 |
| `hubspot.com` | 31 |
| `reddit.com` | 26 |
| `fastly.net` | 25 |
| `epicgames.com` | 24 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `digitwthlabs-qn40suvs-2cc55ye5.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `lensflare.vimeo.com` | `vimeo.com` | subdomain | hagezi_ultimate |
| `bigduckgames.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d4ax0r5detcsu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dk45agakx3yfl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `nd5trgc2rdcy.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d1g4493j0tcwvt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `controller.india.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `bbe2-logger-prod1-119726381.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `ecommstats.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d23rx8p5l6yry7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1zvjxpgjx3irs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `6020071615-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `mars-logging-dev-dp2-423932848491.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `vortex-win-sandbox.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `vssris8yu8f2lyxenfoxeacjm26fun.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `sgp-ads-heytapmobi-pubgw-819691514.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `media.pre.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `ieonline.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `clientstats1-dummy-server-lb-398743415.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `t17.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d3i28n8laz9lyd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1b240xv9h0q8y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `tag-front-109618467.sa-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `tk.d.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `663831524380-files-log-eu-central-1.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `cloudprofiler.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d3f068fvt45f1f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `ad-network-click-sg-688545960.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2sffavqvyl9dp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `tajgx3wulxxhf14lzhqu.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d1q4x2p7t0gq14.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `mcwl3p5gbc30v3.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d27gtglsu4f4y2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `8992624095-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2kdqj6gjm17ok.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d7jy4scahojcu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `5273077702-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `track-ap1.hubspot.com` | `hubspot.com` | subdomain | hagezi_ultimate |
| `global-ad-intl-pri-alisgp.alb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |

