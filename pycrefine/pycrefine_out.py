# pycrefine: 21 places could not be reconstructed reliably; treat the source below as unverified there:
#   - unsupported_version_construct: type parameters (PEP 695) are not decompiled (issue #85) [in <generic parameters of identity> at CALL_INTRINSIC_2 (offset 20); Python 3.12]
#   - ambiguous_expression: default values '.defaults' could not be attached to 'def first(items, default):' [in <generic parameters of first> at MAKE_FUNCTION (offset 18); Python 3.12]
#   - unsupported_version_construct: type parameters (PEP 695) are not decompiled (issue #85) [in <generic parameters of first> at CALL_INTRINSIC_2 (offset 22); Python 3.12]
#   - unsupported_version_construct: type parameters (PEP 695) are not decompiled (issue #85) [in <generic parameters of transform> at CALL_INTRINSIC_2 (offset 38); Python 3.12]
#   - unsupported_version_construct: type parameters (PEP 695) are not decompiled (issue #85) [in <generic parameters of recursive> at CALL_INTRINSIC_2 (offset 20); Python 3.12]
#   - unsupported_version_construct: type parameters (PEP 695) are not decompiled (issue #85) [in Container at LOAD_FROM_DICT_OR_DEREF (offset 16); Python 3.12]
#   - unsupported_version_construct: type parameters (PEP 695) are not decompiled (issue #85) [in Container.<generic parameters of map> at CALL_INTRINSIC_2 (offset 22); Python 3.12]
#   - unsupported_opcode: no handler for SETUP_ANNOTATIONS [in RegistryMeta at SETUP_ANNOTATIONS (offset 12); Python 3.12]
#   - unsupported_opcode: no handler for SETUP_ANNOTATIONS [in Point at SETUP_ANNOTATIONS (offset 10); Python 3.12]
#   - unsupported_opcode: no handler for SETUP_ANNOTATIONS [in Task at SETUP_ANNOTATIONS (offset 10); Python 3.12]
#   - unsupported_version_construct: match statements are not decompiled (issue #85) [in analyze at MATCH_CLASS (offset 52); Python 3.12]
#   - unsupported_version_construct: match statements are not decompiled (issue #85) [in analyze at MATCH_CLASS (offset 106); Python 3.12]
#   - unsupported_version_construct: match statements are not decompiled (issue #85) [in analyze at MATCH_CLASS (offset 150); Python 3.12]
#   - unsupported_version_construct: match statements are not decompiled (issue #85) [in analyze at MATCH_CLASS (offset 196); Python 3.12]
#   - unsupported_version_construct: match statements are not decompiled (issue #85) [in analyze at MATCH_CLASS (offset 274); Python 3.12]
#   - unsupported_version_construct: match statements are not decompiled (issue #85) [in analyze at MATCH_SEQUENCE (offset 304); Python 3.12]
#   - unsupported_version_construct: match statements are not decompiled (issue #85) [in analyze at GET_LEN (offset 308); Python 3.12]
#   - unsupported_version_construct: match statements are not decompiled (issue #85) [in analyze at MATCH_MAPPING (offset 364); Python 3.12]
#   - unsupported_version_construct: match statements are not decompiled (issue #85) [in analyze at GET_LEN (offset 368); Python 3.12]
#   - unsupported_version_construct: match statements are not decompiled (issue #85) [in analyze at MATCH_KEYS (offset 380); Python 3.12]
#   - unsupported_version_construct: match statements are not decompiled (issue #85) [in analyze at MATCH_CLASS (offset 482); Python 3.12]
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
from typing import Any, Callable, ClassVar, Iterable, Iterator, TypeVar
VERSION = sys.version_info
MAGIC = 12648430
Scalar = ('Scalar', None, ('func', 'def Scalar():\n    return ((((int | float) | str) | bool) | None)\n'))
Numeric = ('Numeric', None, ('func', 'def Numeric():\n    return int | float\n'))
Matrix = ('Matrix', None, ('func', 'def Matrix():\n    return list[list[Numeric]]\n'))
T = TypeVar('T')
R = TypeVar('R')
identity = <func>()
first = <func>((None,))
transform = <func>()
recursive = <func>()
Container = <func>()

def counter(start=0):
    value = start
    def increment(step=1):
        nonlocal value
        value += step
        return value

    return increment

def memoize(function):
    cache = {}
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key not in cache:
            cache[key] = function(*args, **kwargs)
        return cache[key]

    wrapper.cache = cache
    return wrapper

def retry(attempts=3):
    def decorator(function):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            errors = []
            for attempt in range(attempts):
                try:
                    pass
                except (ValueError, ArithmeticError) as error:
                    errors.append(error)
                    continue
                return function(*args, **kwargs)
            raise ExceptionGroup('All attempts failed', errors)

        return wrapper

    return decorator

@memoize
def fibonacci(n):
    if n < 2:
        return n
    return (fibonacci((n - 1)) + fibonacci((n - 2)))

class Validated:
    def __init__(self, expected_type):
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
            raise TypeError(f"Expected {self.expected_type.__name__}")
        setattr(instance, self.name, value)

class RegistryMeta(type):
    registry: ClassVar[dict[str, type]] = {}
    @classmethod
    def __prepare__(mcls, name, bases, **kwargs):
        return {}

    def __new__(mcls, name, bases, namespace, **kwargs):
        cls = super().__new__(mcls, name, bases, namespace)
        if name != 'BasePlugin':
            mcls.registry[name] = cls
        return cls

    def __call__(cls, *args, **kwargs):
        instance = super().__call__(*args, **kwargs)
        instance.created = True
        return instance

class BasePlugin(metaclass=RegistryMeta):
    pass

class MathPlugin(BasePlugin):
    def execute(self, x, y):
        return ((x ** 2) + (y ** 2))

class StringPlugin(BasePlugin):
    def execute(self, value):
        return value[::-1]

class Status(Enum):
    CREATED = auto()
    RUNNING = auto()
    FINISHED = auto()
    FAILED = auto()

@dataclass(slots=True, frozen=True)
class Point:
    x: float
    y: float
    def distance(self, other):
        return math.hypot((self.x - other.x), (self.y - other.y))

@dataclass
class Task:
    name: str
    priority: int = 0
    status: Status = Status.CREATED
    metadata: dict[str, Any] = field(default_factory=dict)
    def update(self, **changes):
        for key, value in changes.items():
            if hasattr(self, key):
                setattr(self, key, value)

class User:
    name = Validated(str)
    age = Validated(int)
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"User(name={self.name!r}, age={self.age})"

def analyze(value):
    if value is None:
        value
        return 'NULL'
    if value is True:
        value
        return 'BOOLEAN_TRUE'
    if value is False:
        value
        return 'BOOLEAN_FALSE'
    if () is not None:
        number = ()
        if number < 0:
            int
            return f"NEGATIVE:{number}"
            ()
            int
    if () is not None:
        number = ()
        int
        return f"INTEGER:{number}"
    ()
    int
    if () is not None:
        number = ()
        float
        return f"FLOAT:{number:.4f}"
    ()
    float
    if () is not None:
        text = ()
        if len(text) > 10:
            str
            return f"LONG_STRING:{text[:10]}"
            ()
            str
    if () is not None:
        text = ()
        str
        return f"STRING:{text}"
    ()
    str
    if value and value >= 1:
        first, *rest = value
        value
        return f"LIST:{first}:{len(rest)}"
    value
    if value and value >= 2:
        if ('type', 'name') is not None:
            _unpack, _unpack0 = ('type', 'name')
            if _unpack == 'user':
                _unpack1, _unpack2 = {**value, **value}
                del {}[_unpack1]
                del {}[_unpack2]
                del _unpack1, _unpack2
                extra = {}
                name = _unpack0
                del _unpack, _unpack0
                value
                return f"USER:{name}:{len(extra)}"
        _unpack0
        value
    value
    if () is not None:
        x, y = ()
        return f"POINT:{x}:{y}"
    ()
    return 'UNKNOWN'

def number_generator(start, stop):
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

@contextmanager
def managed_resource(name):
    resource = {'name': name, 'active': True}
    try:
        yield resource
    finally:
        resource['active'] = False

@asynccontextmanager
async def async_resource(name):
    resource = {'name': name, 'active': True}
    try:
        await asyncio.sleep(0)
        yield resource
    finally:
        resource['active'] = False

async def async_worker(value, delay=0.001):
    await asyncio.sleep(delay)
    return value * value

async def async_pipeline(values):
    tasks = [asyncio.create_task(async_worker(value)) for value in values]
    results = await asyncio.gather(*tasks)
    return results

async def async_generator(limit):
    for index in range(limit):
        await asyncio.sleep(0)
        yield (index ** 2)

async def async_consumer():
    result = []
    async for value in async_generator(5):
        result.append(value)
    return result

def exception_test(mode):
    try:
        if mode == 0:
            raise ValueError('value error')
        if mode == 1:
            raise TypeError('type error')
        if mode == 2:
            raise ZeroDivisionError('division error')
        return 'SUCCESS'
    except ValueError as error:
        return f"VALUE:{error}"
    except (TypeError, ArithmeticError) as error:
        return f"OTHER:{error}"
    finally:
        _ = mode

def exception_group_test():
    try:
        raise ExceptionGroup('Multiple failures', [ValueError('invalid value'), TypeError('invalid type'), RuntimeError('runtime failure')])
    finally:
        pass

def comprehension_test(values):
    filtered = [result for item in values if (result := (item ** 2)) > 10]
    mapped = {str(number): (number * 2) for number in values}
    unique = {(number % 5) for number in values}
    nested = [(x, y, (x * y)) for x in range(3) for y in range(3) if x != y]
    return (filtered, mapped, unique, nested)

def unpacking_test(data):
    first, *middle, last = data
    a, b = (10, 20)
    a, b = b, a
    merged = {'x': 1, 'y': 2, 'y': 100, 'z': 3}
    return (first, middle, last, a, b, merged)

def functional_test():
    operations = {'add': operator.add, 'sub': operator.sub, 'mul': operator.mul, 'pow': operator.pow}
    values = [1, 2, 3, 4, 5]
    pipeline = (lambda function: (lambda sequence: list(map(function, sequence))))
    result = pipeline((lambda x: ((x * 3) + 1)))(values)
    composed = functools.reduce((lambda f, g: (lambda x: f(g(x)))), [(lambda x: x + 1), (lambda x: x * 2), (lambda x: x ** 2)])
    return (operations, result, composed(5))

def dynamic_test():
    source = """
def generated_function(x, y):
    return (x ** 2 + y ** 2) ** 0.5
"""
    namespace = {}
    compiled = compile(source, '<generated>', 'exec')
    exec(compiled, namespace)
    function = namespace['generated_function']
    return {'result': function(3, 4), 'name': function.__name__, 'signature': str(inspect.signature(function)), 'code': function.__code__.co_name}

def matrix_multiply(a, b):
    if not a or not b:
        return []
    if len(a[0]) != len(b):
        raise ValueError('Invalid matrix dimensions')
    return [[sum(((a[i][k] * b[k][j]) for k in range(len(b)))) for j in range(len(b[0]))] for i in range(len(a))]

def numeric_operations(x, y):
    return {'add': (x + y), 'sub': (x - y), 'mul': (x * y), 'div': (x / y), 'floordiv': (x // y), 'mod': (x % y), 'pow': (x ** y), 'and': (int(x) & int(y)), 'or': (int(x) | int(y)), 'xor': (int(x) ^ int(y)), 'lshift': (int(x) << int(y)), 'rshift': (int(x) >> int(y))}

def control_flow(value):
    result = 0
    for index in range(value):
        if (index % 15) == 0:
            result += 15
        elif (index % 3) == 0:
            result += 3
        elif (index % 5) == 0:
            result += 5
        else:
            result += index
    result += 100
    return result

def nested_control_flow(a, b, c):
    if a > 0:
        if b > 0:
            if c > 0:
                return 'ALL_POSITIVE'
            if c == 0:
                return 'ZERO_C'
            return 'NEGATIVE_C'
        if b == 0:
            return 'ZERO_B'
        return 'NEGATIVE_B'
    if a == 0:
        return 'ZERO_A'
    return 'NEGATIVE_A'

def add_repr(cls):
    def custom_repr(self):
        values = vars(self)
        return ((f"{cls.__name__}(" + ', '.join((f"{key}={value!r}" for key, value in values.items()))) + ')')

    cls.__repr__ = custom_repr
    return cls

@add_repr
class DynamicObject:
    def __init__(self, **attributes):
        for key, value in attributes.items():
            setattr(self, key, value)

def create_dynamic_class(name, attributes):
    return type(name, (object,), attributes)

class Calculator:
    instance_count = 0
    def __init__(self, value):
        self._value = value
        type(self).instance_count += 1

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        self._value = float(new_value)

    @classmethod
    def from_string(cls, value):
        return cls(float(value))

    @staticmethod
    def square(value):
        return value ** 2

def run_sync_tests():
    print('\n[SYNC TESTS]')
    print('Fibonacci:', fibonacci(15))
    print('Generic:', identity('Python 3.12'))
    print('Recursive:', recursive('X', 5))
    box = Container(100)
    print('Container:', box.map(str))
    increment = counter(10)
    print('Closure:', increment(), increment(5))
    print('Pattern:', analyze([1, 2, 3]))
    print('Generator:', list(flatten([1, [2, [3, 4]], 5])))
    print('Comprehensions:', comprehension_test([1, 2, 3, 4, 5, 6]))
    print('Unpacking:', unpacking_test([10, 20, 30, 40, 50]))
    print('Functional:', functional_test())
    print('Dynamic:', dynamic_test())
    print('Matrix:', matrix_multiply([[1, 2], [3, 4]], [[5, 6], [7, 8]]))
    print('Control:', control_flow(100))
    print('Exception:', exception_test(0))
    with managed_resource('test') as resource:
        print('Context:', resource)
    user = User('Alice', 25)
    print('Descriptor:', user)
    plugin = MathPlugin()
    print('Metaclass:', plugin.execute(3, 4))
    calculator = Calculator.from_string('12.5')
    print('Calculator:', calculator.value)
    print('Square:', calculator.square(5))

async def run_async_tests():
    print('\n[ASYNC TESTS]')
    print('Pipeline:', (await async_pipeline(range(1, 6))))
    print('Consumer:', (await async_consumer()))
    async with async_resource('async-test') as resource:
        print('Async context:', resource)

def main():
    print('=' * 60)
    print('PYTHON 3.12 DECOMPILER STRESS TEST')
    print('Python:', sys.version)
    print('=' * 60)
    run_sync_tests()
    asyncio.run(run_async_tests())
    exception_group_test()
    print('\n[REGISTRY]')
    print(RegistryMeta.registry)
    print('\n[INTROSPECTION]')
    print('Generic parameters:', Container.__type_params__)
    print('Function annotations:', identity.__annotations__)
    print('Function signature:', inspect.signature(identity))
    print('\n[RESULT]')
    print('All tests completed successfully.')

if __name__ == "__main__":
    main()
else:
    pass
