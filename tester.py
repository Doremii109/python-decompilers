
from __future__ import annotations

import asyncio
import functools
import inspect
import math
import operator
import sys
from contextlib import contextmanager, asynccontextmanager
from dataclasses import dataclass, field
from enum import Enum, auto
from typing import (
    Any,
    Callable,
    ClassVar,
    Iterable,
    Iterator,
    TypeVar,
)


# ============================================================
# 01. CONSTANTS / TYPE SYSTEM / PYTHON 3.12 SYNTAX
# ============================================================

VERSION = sys.version_info
MAGIC = 0xC0FFEE

type Scalar = int | float | str | bool | None
type Numeric = int | float
type Matrix = list[list[Numeric]]

T = TypeVar("T")
R = TypeVar("R")


# ============================================================
# 02. GENERIC FUNCTIONS (PEP 695)
# ============================================================

def identity[T](value: T) -> T:
    return value


def first[T](items: Iterable[T], default: T | None = None) -> T | None:
    return next(iter(items), default)


def transform[T, R](
    items: Iterable[T],
    function: Callable[[T], R],
) -> list[R]:
    return [function(item) for item in items]


def recursive[T](value: T, depth: int) -> tuple[T, ...]:
    if depth <= 0:
        return ()

    return (value, *recursive(value, depth - 1))


# ============================================================
# 03. GENERIC CLASSES
# ============================================================

class Container[T]:

    __slots__ = ("_value", "metadata")

    def __init__(self, value: T):
        self._value = value
        self.metadata: dict[str, Any] = {}

    @property
    def value(self) -> T:
        return self._value

    @value.setter
    def value(self, new_value: T) -> None:
        self._value = new_value

    def map[R](self, function: Callable[[T], R]) -> Container[R]:
        return Container(function(self._value))

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self._value!r})"

    def __iter__(self) -> Iterator[T]:
        yield self._value


# ============================================================
# 04. DECORATORS / CLOSURES / NONLOCAL
# ============================================================

def counter(start: int = 0):
    value = start

    def increment(step: int = 1) -> int:
        nonlocal value
        value += step
        return value

    return increment


def memoize(function: Callable[..., Any]):

    cache: dict[tuple[Any, ...], Any] = {}

    @functools.wraps(function)
    def wrapper(*args: Any, **kwargs: Any):

        key = (
            args,
            tuple(sorted(kwargs.items())),
        )

        if key not in cache:
            cache[key] = function(*args, **kwargs)

        return cache[key]

    wrapper.cache = cache
    return wrapper


def retry(attempts: int = 3):

    def decorator(function):

        @functools.wraps(function)
        def wrapper(*args, **kwargs):

            errors = []

            for attempt in range(attempts):
                try:
                    return function(*args, **kwargs)
                except (ValueError, ArithmeticError) as error:
                    errors.append(error)

            raise ExceptionGroup(
                "All attempts failed",
                errors,
            )

        return wrapper

    return decorator


@memoize
def fibonacci(n: int) -> int:

    if n < 2:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# ============================================================
# 05. DESCRIPTORS
# ============================================================

class Validated:

    def __init__(self, expected_type: type):
        self.expected_type = expected_type
        self.name = None

    def __set_name__(self, owner, name):
        self.name = f"_{name}"

    def __get__(self, instance, owner=None):

        if instance is None:
            return self

        return getattr(instance, self.name, None)

    def __set__(self, instance, value):

        if not isinstance(value, self.expected_type):
            raise TypeError(
                f"Expected {self.expected_type.__name__}"
            )

        setattr(instance, self.name, value)


# ============================================================
# 06. METACLASS
# ============================================================

class RegistryMeta(type):

    registry: ClassVar[dict[str, type]] = {}

    @classmethod
    def __prepare__(mcls, name, bases, **kwargs):
        return {}

    def __new__(mcls, name, bases, namespace, **kwargs):

        cls = super().__new__(
            mcls,
            name,
            bases,
            namespace,
        )

        if name != "BasePlugin":
            mcls.registry[name] = cls

        return cls

    def __call__(cls, *args, **kwargs):
        instance = super().__call__(*args, **kwargs)
        instance.created = True
        return instance


class BasePlugin(metaclass=RegistryMeta):
    pass


class MathPlugin(BasePlugin):

    def execute(self, x: int, y: int) -> int:
        return x ** 2 + y ** 2


class StringPlugin(BasePlugin):

    def execute(self, value: str) -> str:
        return value[::-1]


# ============================================================
# 07. DATACLASSES / ENUMS / INHERITANCE
# ============================================================

class Status(Enum):
    CREATED = auto()
    RUNNING = auto()
    FINISHED = auto()
    FAILED = auto()


@dataclass(slots=True, frozen=True)
class Point:
    x: float
    y: float

    def distance(self, other: Point) -> float:
        return math.hypot(
            self.x - other.x,
            self.y - other.y,
        )


@dataclass
class Task:
    name: str
    priority: int = 0
    status: Status = Status.CREATED
    metadata: dict[str, Any] = field(default_factory=dict)

    def update(self, **changes: Any):
        for key, value in changes.items():
            if hasattr(self, key):
                setattr(self, key, value)


class User:

    name = Validated(str)
    age = Validated(int)

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"User(name={self.name!r}, age={self.age})"


# ============================================================
# 08. STRUCTURAL PATTERN MATCHING
# ============================================================

def analyze(value: Any) -> str:

    match value:

        case None:
            return "NULL"

        case True:
            return "BOOLEAN_TRUE"

        case False:
            return "BOOLEAN_FALSE"

        case int() as number if number < 0:
            return f"NEGATIVE:{number}"

        case int() as number:
            return f"INTEGER:{number}"

        case float() as number:
            return f"FLOAT:{number:.4f}"

        case str() as text if len(text) > 10:
            return f"LONG_STRING:{text[:10]}"

        case str() as text:
            return f"STRING:{text}"

        case [first, *rest]:
            return f"LIST:{first}:{len(rest)}"

        case {"type": "user", "name": name, **extra}:
            return f"USER:{name}:{len(extra)}"

        case Point(x, y):
            return f"POINT:{x}:{y}"

        case _:
            return "UNKNOWN"


# для pylingual, pychaos, pycdc-rs, pycrune это пиздец сложна, они не могут его норм декомпилировать
# def command_dispatch(command: dict[str, Any]):
#     match command:
#         case {"action": "add", "x": x, "y": y}:
#             return x + y
#         case {"action": "multiply", "x": x, "y": y}:
#             return x * y
#         case {"action": "power", "x": x, "y": y}:
#             return x ** y
#         case {"action": "concat", "values": [*values]}:
#             return "".join(map(str, values))
#         case {"action": action, **data}:
#             return {
#                 "error": "unknown action",
#                 "action": action,
#                 "data": data,
#             }
#         case _:
#             raise ValueError("Invalid command")


# ============================================================
# 09. GENERATORS / YIELD / SEND / YIELD FROM
# ============================================================

def number_generator(start: int, stop: int):

    current = start

    while current < stop:
        received = yield current

        if received is not None:
            current = received
        else:
            current += 1


def flatten(items):

    for item in items:

        if isinstance(item, (list, tuple)):
            yield from flatten(item)

        else:
            yield item


def accumulator():

    total = 0

    while True:
        value = yield total

        if value is None:
            return total

        total += value


# ============================================================
# 10. CONTEXT MANAGERS
# ============================================================

@contextmanager
def managed_resource(name: str):

    resource = {
        "name": name,
        "active": True,
    }

    try:
        yield resource

    finally:
        resource["active"] = False


@asynccontextmanager
async def async_resource(name: str):

    resource = {
        "name": name,
        "active": True,
    }

    try:
        await asyncio.sleep(0)
        yield resource

    finally:
        resource["active"] = False


# ============================================================
# 11. ASYNC / AWAIT / ASYNC GENERATORS
# ============================================================

async def async_worker(value: int, delay: float = 0.001):

    await asyncio.sleep(delay)

    return value * value


async def async_pipeline(values: Iterable[int]):

    tasks = [
        asyncio.create_task(async_worker(value))
        for value in values
    ]

    results = await asyncio.gather(*tasks)

    return results


async def async_generator(limit: int):

    for index in range(limit):

        await asyncio.sleep(0)

        yield index ** 2


async def async_consumer():

    result = []

    async for value in async_generator(5):
        result.append(value)

    return result


# ============================================================
# 12. EXCEPTION HANDLING / EXCEPTION GROUPS
# ============================================================

def exception_test(mode: int):

    try:

        if mode == 0:
            raise ValueError("value error")

        if mode == 1:
            raise TypeError("type error")

        if mode == 2:
            raise ZeroDivisionError("division error")

        return "SUCCESS"

    except ValueError as error:
        return f"VALUE:{error}"

    except (TypeError, ArithmeticError) as error:
        return f"OTHER:{error}"

    finally:
        _ = mode


def exception_group_test():

    try:

        raise ExceptionGroup(
            "Multiple failures",
            [
                ValueError("invalid value"),
                TypeError("invalid type"),
                RuntimeError("runtime failure"),
            ],
        )

    except* ValueError as group:
        print("Value errors:", len(group.exceptions))

    except* TypeError as group:
        print("Type errors:", len(group.exceptions))

    except* RuntimeError as group:
        print("Runtime errors:", len(group.exceptions))


# ============================================================
# 13. WALRUS / COMPREHENSIONS / UNPACKING
# ============================================================

def comprehension_test(values: list[int]):

    filtered = [
        result
        for item in values
        if (result := item ** 2) > 10
    ]

    mapped = {
        str(number): number * 2
        for number in values
    }

    unique = {
        number % 5
        for number in values
    }

    nested = [
        (x, y, x * y)
        for x in range(3)
        for y in range(3)
        if x != y
    ]

    return filtered, mapped, unique, nested


def unpacking_test(data):

    first, *middle, last = data

    a, b = 10, 20
    a, b = b, a

    merged = {
        **{"x": 1, "y": 2},
        **{"y": 100, "z": 3},
    }

    return first, middle, last, a, b, merged


# ============================================================
# 14. LAMBDA / HIGHER ORDER FUNCTIONS
# ============================================================

def functional_test():

    operations = {
        "add": operator.add,
        "sub": operator.sub,
        "mul": operator.mul,
        "pow": operator.pow,
    }

    values = [1, 2, 3, 4, 5]

    pipeline = (
        lambda function: (
            lambda sequence: list(map(function, sequence))
        )
    )

    result = pipeline(
        lambda x: x * 3 + 1
    )(values)

    composed = functools.reduce(
        lambda f, g: lambda x: f(g(x)),
        [
            lambda x: x + 1,
            lambda x: x * 2,
            lambda x: x ** 2,
        ],
    )

    return operations, result, composed(5)


# ============================================================
# 15. DYNAMIC CODE / INTROSPECTION
# ============================================================

def dynamic_test():

    source = """
def generated_function(x, y):
    return (x ** 2 + y ** 2) ** 0.5
"""

    namespace = {}

    compiled = compile(
        source,
        "<generated>",
        "exec",
    )

    exec(compiled, namespace)

    function = namespace["generated_function"]

    return {
        "result": function(3, 4),
        "name": function.__name__,
        "signature": str(inspect.signature(function)),
        "code": function.__code__.co_name,
    }


# ============================================================
# 16. NUMERIC OPERATIONS / MATRIX
# ============================================================

def matrix_multiply(a: Matrix, b: Matrix) -> Matrix:

    if not a or not b:
        return []

    if len(a[0]) != len(b):
        raise ValueError("Invalid matrix dimensions")

    return [
        [
            sum(
                a[i][k] * b[k][j]
                for k in range(len(b))
            )
            for j in range(len(b[0]))
        ]
        for i in range(len(a))
    ]


def numeric_operations(x: Numeric, y: Numeric):

    return {
        "add": x + y,
        "sub": x - y,
        "mul": x * y,
        "div": x / y,
        "floordiv": x // y,
        "mod": x % y,
        "pow": x ** y,
        "and": int(x) & int(y),
        "or": int(x) | int(y),
        "xor": int(x) ^ int(y),
        "lshift": int(x) << int(y),
        "rshift": int(x) >> int(y),
    }


# ============================================================
# 17. COMPLEX CONTROL FLOW
# ============================================================

def control_flow(value: int):

    result = 0

    for index in range(value):

        if index % 15 == 0:
            result += 15

        elif index % 3 == 0:
            result += 3

        elif index % 5 == 0:
            result += 5

        else:
            result += index

    else:
        result += 100

    return result


def nested_control_flow(a: int, b: int, c: int):

    if a > 0:

        if b > 0:

            if c > 0:
                return "ALL_POSITIVE"

            elif c == 0:
                return "ZERO_C"

            else:
                return "NEGATIVE_C"

        elif b == 0:
            return "ZERO_B"

        else:
            return "NEGATIVE_B"

    elif a == 0:
        return "ZERO_A"

    return "NEGATIVE_A"


# ============================================================
# 18. CLASS DECORATORS / DYNAMIC CLASS CREATION
# ============================================================

def add_repr(cls):

    def custom_repr(self):
        values = vars(self)

        return (
            f"{cls.__name__}("
            + ", ".join(
                f"{key}={value!r}"
                for key, value in values.items()
            )
            + ")"
        )

    cls.__repr__ = custom_repr

    return cls


@add_repr
class DynamicObject:

    def __init__(self, **attributes):

        for key, value in attributes.items():
            setattr(self, key, value)


def create_dynamic_class(name: str, attributes: dict):

    return type(
        name,
        (object,),
        attributes,
    )


# ============================================================
# 19. PROPERTY / STATICMETHOD / CLASSMETHOD
# ============================================================

class Calculator:

    instance_count = 0

    def __init__(self, value: float):
        self._value = value
        type(self).instance_count += 1

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        self._value = float(new_value)

    @classmethod
    def from_string(cls, value: str):
        return cls(float(value))

    @staticmethod
    def square(value: Numeric):
        return value ** 2


# ============================================================
# 20. TEST RUNNER
# ============================================================

def run_sync_tests():

    print("\n[SYNC TESTS]")

    print("Fibonacci:", fibonacci(15))
    print("Generic:", identity("Python 3.12"))
    print("Recursive:", recursive("X", 5))

    box = Container(100)
    print("Container:", box.map(str))

    increment = counter(10)
    print("Closure:", increment(), increment(5))

    print("Pattern:", analyze([1, 2, 3]))
    # print("Dispatch:", command_dispatch({
    #     "action": "power",
    #     "x": 2,
    #     "y": 8,
    # }))

    print("Generator:", list(flatten([1, [2, [3, 4]], 5])))

    print("Comprehensions:", comprehension_test(
        [1, 2, 3, 4, 5, 6]
    ))

    print("Unpacking:", unpacking_test(
        [10, 20, 30, 40, 50]
    ))

    print("Functional:", functional_test())

    print("Dynamic:", dynamic_test())

    print("Matrix:", matrix_multiply(
        [[1, 2], [3, 4]],
        [[5, 6], [7, 8]],
    ))

    print("Control:", control_flow(100))

    print("Exception:", exception_test(0))

    with managed_resource("test") as resource:
        print("Context:", resource)

    user = User("Alice", 25)
    print("Descriptor:", user)

    plugin = MathPlugin()
    print("Metaclass:", plugin.execute(3, 4))

    calculator = Calculator.from_string("12.5")
    print("Calculator:", calculator.value)
    print("Square:", calculator.square(5))


async def run_async_tests():

    print("\n[ASYNC TESTS]")

    print(
        "Pipeline:",
        await async_pipeline(range(1, 6)),
    )

    print(
        "Consumer:",
        await async_consumer(),
    )

    async with async_resource("async-test") as resource:
        print("Async context:", resource)


# ============================================================
# 21. ENTRY POINT
# ============================================================

def main():

    print("=" * 60)
    print("PYTHON 3.12 DECOMPILER STRESS TEST")
    print("Python:", sys.version)
    print("=" * 60)

    run_sync_tests()

    asyncio.run(run_async_tests())

    exception_group_test()

    print("\n[REGISTRY]")
    print(RegistryMeta.registry)

    print("\n[INTROSPECTION]")

    print("Generic parameters:", Container.__type_params__)
    print("Function annotations:", identity.__annotations__)
    print("Function signature:", inspect.signature(identity))

    print("\n[RESULT]")
    print("All tests completed successfully.")


if __name__ == "__main__":
    main()
