import { Hono } from 'hono'
import scores from '../scores.json'

const app = new Hono()

// made-up data, with some bad rows on purpose so the client has to clean it
app.get('/scores', (c) => c.json(scores))

export default app
