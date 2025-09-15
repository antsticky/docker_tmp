CREATE OR REPLACE FUNCTION notify_all_changes()
RETURNS trigger AS $$
DECLARE
  payload TEXT;
BEGIN
  IF TG_OP = 'INSERT' THEN
    payload := json_build_object(
      'operation', TG_OP,
      'table', TG_TABLE_NAME,
      'data', row_to_json(NEW)
    )::TEXT;

  ELSIF TG_OP = 'UPDATE' THEN
    payload := json_build_object(
      'operation', TG_OP,
      'table', TG_TABLE_NAME,
      'old_data', row_to_json(OLD),
      'new_data', row_to_json(NEW)
    )::TEXT;

  ELSIF TG_OP = 'DELETE' THEN
    payload := json_build_object(
      'operation', TG_OP,
      'table', TG_TABLE_NAME,
      'data', row_to_json(OLD)
    )::TEXT;
  END IF;

  PERFORM pg_notify('table_change_channel', payload);
  RETURN NULL;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER users_change_trigger
AFTER INSERT OR UPDATE OR DELETE ON my_schema.users
FOR EACH ROW EXECUTE FUNCTION notify_all_changes();