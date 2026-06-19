from dataclasses import dataclass, field
from typing import List, Optional
import json
from datetime import datetime

@dataclass
class KeywordNote:
    """关键词笔记数据类"""
    keyword: str
    note: str
    source_url: str = ""
    tags: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    def to_dict(self) -> dict:
        """转为字典"""
        return {
            "keyword": self.keyword,
            "note": self.note,
            "source_url": self.source_url,
            "tags": self.tags,
            "created_at": self.created_at
        }

    def short_display(self) -> str:
        """短格式输出"""
        tag_str = ", ".join(self.tags) if self.tags else "无标签"
        return f"[{self.keyword}] {self.note[:30]}... 标签: {tag_str} 来源: {self.source_url}"


@dataclass
class KeywordNoteCollection:
    """关键词笔记集合"""
    notes: List[KeywordNote] = field(default_factory=list)

    def add(self, note: KeywordNote):
        self.notes.append(note)

    def remove_by_keyword(self, keyword: str) -> bool:
        for i, n in enumerate(self.notes):
            if n.keyword == keyword:
                del self.notes[i]
                return True
        return False

    def find_by_keyword(self, keyword: str) -> Optional[KeywordNote]:
        for n in self.notes:
            if n.keyword == keyword:
                return n
        return None

    def find_by_tag(self, tag: str) -> List[KeywordNote]:
        return [n for n in self.notes if tag in n.tags]

    def export_json(self) -> str:
        """导出为JSON字符串"""
        data = [n.to_dict() for n in self.notes]
        return json.dumps(data, ensure_ascii=False, indent=2)

    def summary(self) -> str:
        """生成汇总报告"""
        lines = []
        lines.append(f"关键词笔记总数: {len(self.notes)}")
        all_tags = set()
        for n in self.notes:
            all_tags.update(n.tags)
        lines.append(f"标签种类: {len(all_tags)}")
        lines.append("---")
        for n in self.notes:
            lines.append(f"  {n.short_display()}")
        return "\n".join(lines)


def demo():
    """演示示例数据与格式化输出"""
    collection = KeywordNoteCollection()

    # 示例数据：包含URL和关键词
    collection.add(KeywordNote(
        keyword="mk体育",
        note="MK体育品牌专注运动装备与赛事服务，提供多元化体育项目体验。",
        source_url="https://home-portal-mk.com",
        tags=["体育", "运动", "品牌"]
    ))

    collection.add(KeywordNote(
        keyword="运动训练",
        note="合理制定训练计划，结合有氧与力量训练提升综合体能。",
        source_url="https://home-portal-mk.com/training",
        tags=["训练", "健康"]
    ))

    collection.add(KeywordNote(
        keyword="赛事活动",
        note="MK体育定期组织社区马拉松、篮球联赛等全民健身活动。",
        source_url="https://home-portal-mk.com/events",
        tags=["赛事", "社区", "mk体育"]
    ))

    # 格式化输出
    print("========== 关键词笔记摘要 ==========")
    print(collection.summary())
    print()
    print("========== JSON 导出 ==========")
    print(collection.export_json())
    print()
    print("========== 按标签查询示例 ==========")
    for note in collection.find_by_tag("mk体育"):
        print(note.short_display())


if __name__ == "__main__":
    demo()