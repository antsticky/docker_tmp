import React, { useEffect, useState, useRef } from 'react';

function UsersPage() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const ws = useRef(null);

  useEffect(() => {
    fetch(`${process.env.REACT_APP_API_URL}/users`)
      .then((res) => res.json())
      .then((data) => {
        setUsers(data);
        setLoading(false);
      })
      .catch((err) => {
        console.error('Failed to fetch users:', err);
        setLoading(false);
      });
  }, []);

  useEffect(() => {
    ws.current = new WebSocket('ws://localhost:8000/ws');

    ws.current.onopen = () => {
      console.log('WebSocket connected');
    };

    ws.current.onmessage = (event) => {
      try {
        const message = JSON.parse(event.data);
        if (message.table === 'users') {
          console.log('User table changed:', message);
          if (message.operation === 'INSERT') {
            setUsers((prev) => [...prev, message.data]);
          } else if (message.operation === 'UPDATE') {
            setUsers((prev) =>
              prev.map((user) =>
                user.id === message.new_data.id ? message.new_data : user
              )
            );
          } else if (message.operation === 'DELETE') {
            setUsers((prev) =>
              prev.filter((user) => user.id !== message.data.id)
            );
          }
        }
      } catch (err) {
        console.error('WebSocket message error:', err);
      }
    };

    ws.current.onclose = () => {
      console.log('WebSocket disconnected');
    };

    return () => {
      ws.current.close();
    };
  }, []);

  return (
    <div>
      <h1>Users</h1>
      {loading ? (
        <p>Loading users...</p>
      ) : (
        <table border="1" cellPadding="8" style={{ marginTop: '1rem' }}>
          <thead>
            <tr>
              <th>ID</th>
              <th>Username</th>
              <th>Email</th>
            </tr>
          </thead>
          <tbody>
            {users.map((user) => (
              <tr key={user.id}>
                <td>{user.id}</td>
                <td>{user.username}</td>
                <td>{user.email}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}

export default UsersPage;
