# 时光倒拨·午夜倒序年记的素材与参数

准备人物、合照、物件特写和户外留白。优先使用明暗相间的照片，首屏会同时出现多张。

## 如何填写

- inputs 按槽位顺序列出工作区内的真实文件路径，支持 JPEG、PNG、WebP 和 TIFF。脚本先校正 EXIF 方向，再裁切画面。
- cycle 默认关闭。只有用户接受重复素材时才可开启，按输入顺序循环填满空位。
- audio 可选，使用用户有权使用的本地音轨或带音轨的 MP4。音轨从头开始，过长截断，过短补静音，未传时导出无声视频。
- 支持从第一项开始按顺序部分覆盖 words，省略的尾项沿用默认。换字前检查字库和长度，保留必要的换行。
- 依次为开场左句、指针旁文案、回望左句、第二段指针旁文案、新年结语。

以下 JSON 展示完整槽位顺序，文件名仅用于说明。执行时换成实际投放返回的相对路径。

```json
{
  "inputs": [
    "media/01.jpg",
    "media/02.jpg",
    "media/03.jpg",
    "media/04.jpg",
    "media/05.jpg",
    "media/06.jpg",
    "media/07.jpg",
    "media/08.jpg",
    "media/09.jpg",
    "media/10.jpg",
    "media/11.jpg",
    "media/12.jpg",
    "media/13.jpg",
    "media/14.jpg",
    "media/15.jpg",
    "media/16.jpg",
    "media/17.jpg"
  ],
  "words": [
    "As (2026) draws to its close",
    "How should I learn to say goodbye?",
    "Reflecting on 2026",
    "I can let you go without much reluctance.",
    "2027 is the new blank page."
  ]
}
```

## 预览与发布前检查

使用 R18 版时间轴。月历和手写月份按 2026 年固定，改文案不会重排历法。检查转动指针及月历交接。

输出画布为 1280 × 720，共 870 帧，每秒 30 帧。质检图的六格从左到右、从上到下对应原时间轴第 14, 117, 280, 482, 660, 810 帧，首帧编号为 0。必要时再查看完整视频。
