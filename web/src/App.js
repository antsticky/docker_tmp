import { BrowserRouter, Routes, Route } from 'react-router';
import UsersPage from './pages/UsersPage';
import PostsPage from './pages/PostsPage';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/users" element={<UsersPage />} />
        <Route path="/posts" element={<PostsPage />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;