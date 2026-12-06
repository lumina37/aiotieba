import pytest

import aiotieba as tb
from aiotieba import ContentType


@pytest.mark.flaky(reruns=2, reruns_delay=5.0)
@pytest.mark.asyncio
async def test_get_user_posts_pc(client: tb.Client):
    portrait = "tb.1.8277e641.gUE2cTq4A4z5fi2EHn5k3Q"
    uposts = await client.get_user_posts_pc(portrait)

    ##### PcUserPost #####
    upost = uposts[0]
    assert len(upost.contents) > 0
    assert upost.fid > 0
    assert upost.pid > 0
    assert upost.content_type in [ContentType.POST, ContentType.COMMENT]
    assert upost.create_time > 0

    # 以下为PC侧独有 ppid仅在楼中楼有效
    comment = next((p for p in uposts if p.content_type == ContentType.COMMENT), None)
    if comment is not None:
        assert comment.ppid > 0
        assert comment.ppid != comment.pid

    ##### UserInfo_pcu #####
    user = upost.user
    assert user.user_id == upost.author_id
    assert user.portrait.startswith("tb.")
    assert user.user_name != ""
    assert user.nick_name_new != ""

    ##### Thread_pcup #####
    thread = upost.thread
    assert thread
    assert thread.fid == upost.fid
    assert thread.title != ""
    assert thread.create_time > 0
    assert thread.view_num > 0
    assert thread.reply_num > 0
    assert thread.type != tb.ThreadType.UNKNOWN

    # 以下为PC侧独有
    assert thread.fname != ""
    assert thread.pid > 0
    assert thread.user.user_id > 0
    assert thread.last_time > 0

    ##### Forum_pcup #####
    forum = thread.forum
    assert forum
    assert forum.fid == thread.fid

    # 以下为PC侧独有
    assert forum.fname == thread.fname
