from contextlib import contextmanager
from unittest import mock

import pytest

from mppsolar.outputs import postgres as pg_mod


def _sample_data():
    return {
        "_command": "QPIGS",
        "_command_description": "General Status Parameters inquiry",
        "raw_response": ["(230.0", ""],
        "AC Output Voltage": [230.0, "V"],
    }


@contextmanager
def _mock_psycopg2(mock_conn=None):
    with (
        mock.patch.object(pg_mod, "psycopg2") as mock_pg,
        mock.patch.object(pg_mod, "register_adapter", create=True),
        mock.patch.object(pg_mod, "Json", create=True),
    ):
        if mock_conn is not None:
            mock_pg.connect.return_value = mock_conn
        yield mock_pg


def test_postgres_default_table_and_unnamed():
    mock_conn = mock.MagicMock()
    mock_cursor = mock.MagicMock()
    mock_conn.cursor.return_value = mock_cursor

    with _mock_psycopg2(mock_conn):
        out = pg_mod.postgres()
        msgs = out.output(
            data=_sample_data(),
            postgres_url="postgresql://u:p@localhost:5432/db",
            name="unnamed",
        )

    mock_cursor.execute.assert_called_once()
    sql, params = mock_cursor.execute.call_args.args
    assert sql.startswith("insert into mppsolar ")
    assert params[0] == "QPIGS"
    assert "name" not in msgs[0]
    mock_conn.commit.assert_called_once()
    mock_conn.close.assert_called_once()


def test_postgres_custom_table_and_device_name():
    mock_conn = mock.MagicMock()
    mock_cursor = mock.MagicMock()
    mock_conn.cursor.return_value = mock_cursor

    with _mock_psycopg2(mock_conn):
        out = pg_mod.postgres()
        msgs = out.output(
            data=_sample_data(),
            postgres_url="postgresql://u:p@localhost:5432/db",
            postgres_table="bms_metrics",
            name="bms_pack_1",
        )

    sql, _ = mock_cursor.execute.call_args.args
    assert sql.startswith("insert into bms_metrics ")
    assert msgs[0]["name"] == "bms_pack_1"


def test_postgres_rejects_invalid_table_name():
    with _mock_psycopg2():
        out = pg_mod.postgres()
        with pytest.raises(ValueError, match="Invalid PostgreSQL table name"):
            out.output(
                data=_sample_data(),
                postgres_url="postgresql://u:p@localhost:5432/db",
                postgres_table="mppsolar; DROP TABLE users;--",
            )
