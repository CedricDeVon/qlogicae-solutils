__all__ = (
    "TimeManager",
)

_TimeManager = None
_ImportManager = None

_time = None
_datetime = None
_TimeUnit = None
_TimeZonePluginDataManager = None


def _allocate():
    global _allocate
    global _TimeManager

    from .abstract_manager import AbstractManager

    class __TimeManager(AbstractManager()):
        __slots__ = (
            "_TIME_UNIT_TO_NANOSECONDS",
        )

        def __init__(self):
            super().__init__()

            self.construct()

        @property
        @AbstractManager().apply_method_decorator()
        def current_iso8601_date(self):
            return _datetime().date.today().strftime(
                "%Y-%m-%d",
            )

        @property
        @AbstractManager().apply_method_decorator()
        def current_nanosecond(self):
            return _time().time_ns()

        @property
        @AbstractManager().apply_method_decorator()
        def current_microsecond(self):
            return self.current_nanosecond // 1_000

        @property
        @AbstractManager().apply_method_decorator()
        def current_millisecond(self):
            return self.current_nanosecond // 1_000_000

        @property
        @AbstractManager().apply_method_decorator()
        def current_second(self):
            return _datetime().now(
                _TimeZonePluginDataManager()
                    .read_singleton()
                    .read_selected_time_zone_type(),
            ).second

        @property
        @AbstractManager().apply_method_decorator()
        def current_minute(self):
            return _datetime().now(
                _TimeZonePluginDataManager()
                    .read_singleton()
                    .read_selected_time_zone_type(),
            ).minute

        @property
        @AbstractManager().apply_method_decorator()
        def current_hour(self):
            return _datetime().now(
                _TimeZonePluginDataManager()
                    .read_singleton()
                    .read_selected_time_zone_type(),
            ).hour

        @property
        @AbstractManager().apply_method_decorator()
        def current_day(self):
            return _datetime().now(
                _TimeZonePluginDataManager()
                    .read_singleton()
                    .read_selected_time_zone_type(),
            ).day

        @property
        @AbstractManager().apply_method_decorator()
        def current_week(self):
            return _datetime().now().isocalendar().week

        @property
        @AbstractManager().apply_method_decorator()
        def current_month(self):
            return _datetime().now(
                _TimeZonePluginDataManager()
                    .read_singleton()
                    .read_selected_time_zone_type(),
            ).month

        @property
        @AbstractManager().apply_method_decorator()
        def current_year(self):
            return _datetime().now(
                _TimeZonePluginDataManager()
                    .read_singleton()
                    .read_selected_time_zone_type(),
            ).year

        @property
        @AbstractManager().apply_method_decorator()
        def current_decade(self):
            return self.current_year // 10

        @property
        @AbstractManager().apply_method_decorator()
        def current_century(self):
            return (
                self.current_year - 1
            ) // 100 + 1

        @property
        @AbstractManager().apply_method_decorator()
        def current_millenium(self):
            return (
                self.current_year - 1
            ) // 1000 + 1

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager


            if not _ImportManager:
                from .import_manager import ImportManager

                global _time
                global _datetime
                global _TimeUnit
                global _TimeZonePluginDataManager

                _ImportManager = (
                    ImportManager
                )

                _time = (
                    _ImportManager().read_singleton().import_module(
                        path="time",
                    )
                )
                _datetime = (
                    _ImportManager().read_singleton().import_module(
                        path="datetime",
                    )
                )
                _TimeUnit = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.time_unit",
                        member="TimeUnit",
                        is_member_callable=True,
                    )
                )
                _TimeZonePluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.time_zone_plugin_data_manager",
                        member="TimeZonePluginDataManager",
                        is_member_callable=True,
                    )
                )

            self._TIME_UNIT_TO_NANOSECONDS = {
                _TimeUnit().NANOSECOND: 1.0,
                _TimeUnit().MICROSECOND: 1e3,
                _TimeUnit().MILLISECOND: 1e6,
                _TimeUnit().SECOND: 1e9,
                _TimeUnit().MINUTE: 60e9,
                _TimeUnit().HOUR: 3600e9,
                _TimeUnit().DAY: 86400e9,
                _TimeUnit().WEEK: 604800e9,
                _TimeUnit().MONTH: 2629746e9,
                _TimeUnit().YEAR: 31556952e9,
                _TimeUnit().DECADE: 315569520e9,
                _TimeUnit().CENTURY: 3155695200e9,
                _TimeUnit().MILLENNIUM: 31556952000e9,
            }

            return True

        @AbstractManager().apply_method_decorator()
        def calculate_elapsed_time(
            self,
            start,
            time_unit=None,
        ):
            if time_unit is None:
                time_unit = _TimeUnit().SECOND

            return self.convert_time_unit(
                _time().time_ns() - start,
                _TimeUnit().NANOSECOND,
                time_unit,
            )

        @AbstractManager().apply_method_decorator()
        def calculate_duration_time(
            self,
            start,
            end,
            time_unit=None,
        ):
            if time_unit is None:
                time_unit = _TimeUnit().SECOND

            return self.convert_time_unit(
                end - start,
                _TimeUnit().NANOSECOND,
                time_unit,
            )

        @AbstractManager().apply_method_decorator()
        def convert_time_unit(
            self,
            value,
            input_time_unit=None,
            output_time_unit=None,
        ):
            if input_time_unit is None:
                input_time_unit = _TimeUnit().SECOND

            if output_time_unit is None:
                output_time_unit = _TimeUnit().SECOND

            if input_time_unit is output_time_unit:
                return float(value)

            nanoseconds = (
                value
                * self._TIME_UNIT_TO_NANOSECONDS[input_time_unit]
            )

            return (
                nanoseconds
                / self._TIME_UNIT_TO_NANOSECONDS[output_time_unit]
            )

    _TimeManager = __TimeManager
    _allocate = lambda: None


def TimeManager():
    if _TimeManager is None:
        _allocate()

    return _TimeManager


# TimeManager()


