# 古图引用政策（2027-01-02）

一句话：**古图只留出处，不落地仓库**。图给人看、给模型当参考都可以，但不进版本库。

## 一、为什么

同事 2027-01-02 的意见，原话是"这些图连仓库都不进"。理由站得住：

1. **公有领域判断按辖区不同**。古籍原件早过版权期，但"数字化扫描件"可能另有数据库权或馆藏条款，各国口径不一样，不能一律当 PD 用。
2. **删不干净**。大图一旦提交，就留在 git 历史里，`git rm` 只删当前版本，历史里还在；仓库会永久背着许可风险。
3. 我们要的其实不是图，是**"这只精灵参考了哪一幅"**这条信息。信息用 JSON 记，几十字节；图用 PNG 记，几百 KB 起。

## 二、规则

1. `refs/` 与 `docs/shanhai/refs/` 下的图片、PDF、DJVU 一律不进仓库，已在 `.gitignore` 里挡掉。
2. 需要看图时临时下载到 `refs/`，用完即弃；仓库里只留 `data/reference-manifest.json`。
3. manifest 每条必须写明：来源库、图本与卷次、URL、sha1、字节数、许可、核查日期。
4. 成品精灵必须能答出"参考自哪一幅"：manifest 的 `sprites` 段就是这张对照表；没填的写 `pending`，不许空着当已核。
5. 许可拿不准的一律标 `reference-only`，不进产品、不进对外素材。
6. 校验脚本 `python3 docs/shanhai/refcheck.py`，出片与提交前跑一次。

## 三、manifest 结构

文件：`docs/shanhai/data/reference-manifest.json`

```json
{
  "schema": "shanhai-reference-manifest/1",
  "updated": "2027-01-02",
  "sources": [
    {
      "id": "cadal-06050842",
      "edition": "山海經·卷一~卷五（郭璞撰）",
      "repository": "Wikimedia Commons",
      "file": "CADAL06050842 山海經·卷一~卷五.djvu",
      "url": "https://upload.wikimedia.org/...",
      "sha1": "58fbd50a6c17d1bea8dbea2f13bc4400366a75f8",
      "bytes": 6202944,
      "license": "Public domain",
      "license_note": "古籍原件公有领域；扫描件由馆藏机构数字化，商用前复核馆藏条款",
      "verified_at": "2027-01-02",
      "usable_for": "reference-only"
    }
  ],
  "sprites": {
    "lushu": {
      "cn": "鹿蜀",
      "status": "pending",
      "refs": [
        {"source": "cadal-06050842", "page": null, "crop": null,
         "note": "南山经首，待定位到具体页与坐标"}
      ]
    }
  }
}
```

字段含义：

| 字段 | 说明 |
|---|---|
| `source` | 指向 `sources[].id`，硬约束，必须存在 |
| `page` | 该精灵在图本里的页序；`null` 表示尚未定位 |
| `crop` | 该页上的裁切框 `[x,y,w,h]`（像素，按原图分辨率）；`null` 表示整页 |
| `status` | `pending` 未核 / `located` 已定位 / `verified` 已核对过与原文一致 |

## 四、现在到哪一步

- 已登记 **4 个公有领域图本**（郭璞注诸本，Wikimedia Commons，许可 Public domain，sha1 已核）：
  - `cadal-06050842` 山海經·卷一~卷五
  - `cadal-09001968` 山海經·上（郭璞注、郝懿行）
  - `nlc-403-18607` 山海經 卷一十五（国图藏）
  - `ssid-12905391` 山海經 1
- 12 只精灵的逐只定位**还没做**，manifest 里一律 `pending`、`page: null`。这是诚实状态，不是已完成。

## 五、下一步怎么补（按需，不着急）

1. 下载某本图本 → 找该异兽所在页 → 记 `page` 与 `crop` → 人工比对原文形貌 → 改 `status: verified`。
2. 只对有出片需求的精灵做，不做全量；190 只不需要一次做完。
3. 图本之间画法不同（蒋应镐本重形似、汪绂本重线描），`note` 里写清"参考的是哪一本的哪一处特征"，别只写书名。

## 六、为什么不能照抄别家图鉴站的图

几个开源山海经图鉴站（Gitee 上的、以及若干站点）本身**没有声明许可**，它们的配图可能是自己画的、也可能是从别处扒的。字段设计可以看，图片和 JSON 都不能搬。
