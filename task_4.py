from __future__ import annotations


IS_DELETED_MESSAGE = "Цей коментар було видалено."


class Comment:
    content: str
    author: str
    replies: list[Comment]
    is_deleted: bool

    def __init__(self, content: str, author: str) -> None:
        self.replies = []
        self.content = content
        self.author = author
        self.is_deleted = False

    def add_reply(self, reply: Comment):
        self.replies.append(reply)

    def remove_reply(self):
        self.content = IS_DELETED_MESSAGE
        self.is_deleted = True

    def display(self):
        print(self)

    def __str__(self, level: int = 0):
        text = IS_DELETED_MESSAGE if self.is_deleted else f"{self.author}: {self.content}"
        result = "    " * level + text + "\n"
        for reply in self.replies:
            result += reply.__str__(level + 1)
        return result


if __name__ == "__main__":
    root_comment = Comment("Яка чудова книга!", "Бодя")
    reply1 = Comment("Книга повне розчарування :(", "Андрій")
    reply2 = Comment("Що в ній чудового?", "Марина")

    root_comment.add_reply(reply1)
    root_comment.add_reply(reply2)

    reply1_1 = Comment("Не книжка, а перевели купу паперу ні нащо...", "Сергій")
    reply1.add_reply(reply1_1)
    reply1.remove_reply()

    root_comment.display()
