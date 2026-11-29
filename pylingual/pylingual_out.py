# Decompiled with PyLingual (https://pylingual.io)
# Internal filename: 'tester.py'
# Bytecode version: 3.12.0rc2 (3531)
# Source timestamp: 2026-11-29 08:58:16 UTC (1795942696)

# ***<module>: Failure: Compilation Error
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
def Scalar():
    return int | float | str | bool | None
def Numeric():
    return int | float
def Matrix():
    return list[list[Numeric]]
T = TypeVar('T')
R = TypeVar('R')
def identity(value: T=(T := 'T')) -> T:
    # ***<module>.identity, None: Failure: Missing bytecode
    return value
def first(items: Iterable[T], default: T | None=None) -> T | None:
    # ***<module>.first, None: Failure: Missing bytecode
    return next(iter(items), default)
# return ((T := +'T'), (R := +'R'))
def transform(items: Iterable[T], function: Callable[[T], R]) -> list[R]:
    # ***<module>.transform, None: Failure: Missing bytecode
    return [function(item) for item in items]
def recursive(value: T, depth: int=+'T') -> tuple[T, ...]:
    # ***<module>.recursive, None: Failure: Missing bytecode
    if depth <= 0:
        return ()
    else:
        return (value, *recursive(value, depth - 1))
.type_params = ((T := +'T'),)
class Container((+.type_params, .generic_base), .generic_base):
    # ***<module>.Container, None: Failure: Compilation Error
    __type_params__ = .type_params
    __slots__ = ('_value', 'metadata')
    def __init__(self, value: T):
        # ***<module>.Container.__init__, None: Failure: Missing bytecode
        self._value = value
        self.metadata = {}
    @property
    def value(self) -> T:
        # ***<module>.Container.value, None: Failure: Missing bytecode
        return self._value
    @value.setter
    def value(self, new_value: T) -> None:
        # ***<module>.Container.value, None: Failure: Missing bytecode
        self._value = new_value
    def map(self, function: Callable[[T], R]=(R := +'R')) -> Container[R]:
        # ***<module>.Container.map, None: Failure: Missing bytecode
        return Container(function(self._value))
    def __repr__(self) -> str:
        # ***<module>.Container.__repr__, None: Failure: Missing bytecode
        return f'{type(self).__name__}({self._value!r})'
    def __iter__(self) -> Iterator[T]:
        # ***<module>.Container.__iter__, None: Failure: Missing bytecode
        yield self._value
def counter(start: int=0):
    value = start
    def increment(step: int=1) -> int:
        nonlocal value
        value += step
        return value
    return increment
def memoize(function: Callable[..., Any]):
    cache = {}
    @functools.wraps(function)
    def wrapper(*args: Any, **kwargs: Any):
        key = (args, tuple(sorted(kwargs.items())))
        if key not in cache:
            cache[key] = function(*args, **kwargs)
        return cache[key]
    wrapper.cache = cache
    return wrapper
def retry(attempts: int=3):
    def decorator(function):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            errors = []
            for attempt in range(attempts):
                try:
                    return function(*args, **kwargs)
                except (ValueError, ArithmeticError) as error:
                    errors.append(error)
                else:
                    pass
            raise ExceptionGroup('All attempts failed', errors)
        return wrapper
    return decorator
@memoize
def fibonacci(n: int) -> int:
    if n < 2:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
class Validated:
    def __init__(self, expected_type: type):
        self.expected_type = expected_type
        self.name = None
    def __set_name__(self, owner, name):
        self.name = f'_{name}'
    def __get__(self, instance, owner=None):
        if instance is None:
            return self
        else:
            return getattr(instance, self.name, None)
    def __set__(self, instance, value):
        if not isinstance(value, self.expected_type):
            raise TypeError(f'Expected {self.expected_type.__name__}')
        else:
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
    def execute(self, x: int, y: int) -> int:
        return x ** 2 + y ** 2
class StringPlugin(BasePlugin):
    def execute(self, value: str) -> str:
        return value[::(-1)]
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
        return math.hypot(self.x - other.x, self.y - other.y)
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
        return f'User(name={self.name!r}, age={self.age})'
def analyze(value: Any) -> str:
    # irreducible cflow, using cdg fallback
    # ***<module>.analyze: Failure: Compilation Error
    match value:
        case None:
            return 'NULL'
        case True:
            return 'BOOLEAN_TRUE'
        case False:
            return 'BOOLEAN_FALSE'
    case int() as completion:
        pass
    return f'NEGATIVE:{number}'
    case int() as completion:
        return f'INTEGER:{number}'
        case float() as completion:
            return f'FLOAT:{number:.4f}'
            case str() as command if len(text) > 10:
                pass
    return f'LONG_STRING:{text[:10]}'
    case str() as completion:
        return f'STRING:{text}'
        case [desc]:
            pass
    return f'LIST:{first}:{len(rest)}'
        case {'type': 'user', 'name': app_name} as result:
            pass
    return f'USER:{name}:{len(extra)}'
        case Point(op, record_type):
            return f'POINT:{x}:{y}'
            return 'UNKNOWN'
def number_generator(start: int, stop: int):
    # irreducible cflow, using cdg fallback
    if False: yield
    current = start
    while current < stop:
            received = (yield current)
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
    if False: yield
    total = 0
    while True:
        value = (yield total)
        if value is None:
            return total
        else:
            total += value
@contextmanager
def managed_resource(name: str):
    resource = {'name': name, 'active': True}
    try:
        yield resource
    finally:
        resource['active'] = False
@asynccontextmanager
async def async_resource(name: str):
    # irreducible cflow, using cdg fallback
    if False: yield
    # ***<module>.async_resource: Failure: Compilation Error
    resource = {'name': name, 'active': True}
        await asyncio.sleep(0)
        try:
            yield resource
        finally:
            resource['active'] = False
async def async_worker(value: int, delay: float=0.001):
    await asyncio.sleep(delay)
    return value * value
async def async_pipeline(values: Iterable[int]):
    tasks = [asyncio.create_task(async_worker(value)) for value in values]
    results = await asyncio.gather(*tasks)
    return results
async def async_generator(limit: int):
    for index in range(limit):
        await asyncio.sleep(0)
        yield (index ** 2)
async def async_consumer():
    result = []
    async for value in async_generator(5):
        result.append(value)
    return result
def exception_test(mode: int):
    # irreducible cflow, using cdg fallback
    # ***<module>.exception_test: Failure: Compilation Error
    if mode == 0:
        raise ValueError('value error')
    else:
        if mode == 1:
            raise TypeError('type error')
        else:
            if mode == 2:
                raise ZeroDivisionError('division error')
        _ = mode
        return 'SUCCESS'
        except ValueError as error:
                return f'VALUE:{error}'
            except (TypeError, ArithmeticError) as error:
                    return f'OTHER:{error}'
def exception_group_test():
    # irreducible cflow, using cdg fallback
    # ***<module>.exception_group_test: Failure: Compilation Error
    raise ExceptionGroup('Multiple failures', [ValueError('invalid value'), TypeError('invalid type'), RuntimeError('runtime failure')])
        case [] as group:
                print('Value errors:', len(group.exceptions))
                        case TypeError as group:
                                print('Type errors:', len(group.exceptions))
                                    group = None
                                    del group
                                        del RuntimeError
                                        case None as group:
                                                print('Runtime errors:', len(group.exceptions))
def comprehension_test(values: list[int]):
    # ***<module>.comprehension_test: Failure: Different control flow
    filtered = [result for item in values if (result := item ** 2) > 10]
    mapped = {str(number): number * 2 for number in values}
    unique = {number % 5 for number in values}
    nested = [(x, y, x * y) for x in range(3) for y in range(3)]
    return (filtered, mapped, unique, nested)
def unpacking_test(data):
    first, *middle, last = data
    a, b = (10, 20)
    a, b = (b, a)
    merged = {**{'x': 1, 'y': 2}, **{'y': 100, 'z': 3}}
    return (first, middle, last, a, b, merged)
def functional_test():
    operations = {'add': operator.add, 'sub': operator.sub, 'mul': operator.mul, 'pow': operator.pow}
    values = [1, 2, 3, 4, 5]
    pipeline = lambda function: lambda sequence: list(map(function, sequence))
    result = pipeline(lambda x: x * 3 + 1)(values)
    composed = functools.reduce(lambda f, g: lambda x: f(g(x)), [lambda x: x + 1, lambda x: x * 2, lambda x: x ** 2])
    return (operations, result, composed(5))
def dynamic_test():
    source = '\ndef generated_function(x, y):\n    return (x ** 2 + y ** 2) ** 0.5\n'
    namespace = {}
    compiled = compile(source, '<generated>', 'exec')
    exec(compiled, namespace)
    function = namespace['generated_function']
    return {'result': function(3, 4), 'name': function.__name__, 'signature': str(inspect.signature(function)), 'code': function.__code__.co_name}
def matrix_multiply(a: Matrix, b: Matrix) -> Matrix:
    # ***<module>.matrix_multiply: Failure: Compilation Error
    if not a or not b:
        return []
    else:
        if len(a[0]) != len(b):
            raise ValueError('Invalid matrix dimensions')
        else:
            <Code311 code object counter at 0x79a3221bf350, file tester.py>, line 98 = [[sum((a[i][k] * b[k][j] for k in range(len(b)))) for j in range(len(a))] for i in range(len(a))]
def numeric_operations(x: Numeric, y: Numeric):
    # ***<module>.numeric_operations: Failure: Different bytecode
    return {'add': x + y, 'sub': x - y, 'mul': x * y, 'div': x / y, 'floordiv': x // y, 'mod': x % y, 'pow': x ** y, 'and': x ** y, 'or': int(x) & int(y), 'xor': int(x) ^ int(y), 'lshift': int(x) << int(y), 'rshift': int(x) >> int(y)}
def control_flow(value: int):
    result = 0
    for index in range(value):
        if index % 15 == 0:
            result += 15
        else:
            if index % 3 == 0:
                result += 3
            else:
                if index % 5 == 0:
                    result += 5
                else:
                    result += index
    result += 100
    return result
def nested_control_flow(a: int, b: int, c: int):
    if a > 0:
        if b > 0:
            if c > 0:
                return 'ALL_POSITIVE'
            else:
                if c == 0:
                    return 'ZERO_C'
                else:
                    return 'NEGATIVE_C'
        else:
            if b == 0:
                return 'ZERO_B'
            else:
                return 'NEGATIVE_B'
    else:
        if a == 0:
            return 'ZERO_A'
        else:
            return 'NEGATIVE_A'
def add_repr(cls):
    def custom_repr(self):
        values = vars(self)
        return f'{cls.__name__}(' + ', '.join((f'{key}={value!r}' for key, value in values.items())) + ')'
    cls.__repr__ = custom_repr
    return cls
@add_repr
class DynamicObject:
    def __init__(self, **attributes):
        for key, value in attributes.items():
            setattr(self, key, value)
def create_dynamic_class(name: str, attributes: dict):
    return type(name, (object,), attributes)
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
    print('Pipeline:', await async_pipeline(range(1, 6)))
    print('Consumer:', await async_consumer())
    async with async_resource('async-test') as resource:
        print('Async context:', resource)
def main():
    print('============================================================')
    print('PYTHON 3.12 DECOMPILER STRESS TEST')
    print('Python:', sys.version)
    print('============================================================')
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
if __name__ == '__main__':
    main()