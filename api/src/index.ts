import { Hono } from 'hono'
import books from '../books.json'
import scores from '../scores.json'

const app = new Hono()

// both lists have some bad or awkward rows on purpose, so the clients have to handle them
app.get('/books', (c) => c.json(books))
app.get('/scores', (c) => c.json(scores))

export default app
