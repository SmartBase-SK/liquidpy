from jinja2 import Environment
from jinja2.lexer import Token, TokenStream
from liquid.exts.standard import LiquidStandardExtension
from liquid.utils import look_token, peek_tokens


def _stream_with_pushed_tokens():
    stream = TokenStream(
        iter(Token(1, "name", value) for value in "abcdef"), None, None
    )
    peek_tokens(stream, 3)
    stream.skip()
    return stream


def _values(stream):
    return [token.value for token in stream]


def test_look_token_keeps_the_order_of_pushed_tokens():
    stream = _stream_with_pushed_tokens()

    assert look_token(stream).value == "c"
    assert _values(stream) == list("bcdef")


def test_peek_tokens_keeps_the_order_of_pushed_tokens():
    stream = _stream_with_pushed_tokens()

    assert [token.value for token in peek_tokens(stream, 1)] == ["b"]
    assert _values(stream) == list("bcdef")


def test_filter_stream_keeps_the_token_order_after_a_failed_range_check():
    env = Environment(extensions=[LiquidStandardExtension])
    source = "{{ f(2.(a.b)) }}"

    tokens = env._tokenize(env.preprocess(source), None, None)

    assert "".join(str(token.value) for token in tokens) == source.replace(" ", "")
