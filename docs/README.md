# Notifications Architecture design


### Microserivce Architecture

- Multiple services responsible for independent sections of the backend.
- Publish updates to their resources to a broker using specific queues.
- Consume the updates they want to subscribe to.
- Change their own resources in response to these updates.

### Broker Layer

- Producers 'produce' messages in json format (sent over bytes) to queues e.g `appointment.create`
- Consumers subscribe to these ques and pick up messages as they come in.
- Ensures consistency since the broker never duplicates message consumption from the same subscriber. i.e two notification pods won't consume the same message.

### Celery

- Can be used or can use a custom task solution leveraging Background tasks or Apscheduler.
- What we want here is the ability to pickup task like sending emails in the background, keeping the main thread unoccupied while ensuring consistency and scalability.
- Celery comes prepackaged to horizontally scale because it leverages Redis or RabbitMQ to lock on tasks & has robust failure recovery.
- Less adaptable than a custom solution and comes with a lot of overhead.

### Sending the notifications

- Each channel has multiple vendors to pick from.
- Send asynchronous requests to these third-parties.
- Log failed responses: this can be done using logging lib & datadog / prometheus OR use a NoSQL db.
- Ensure tasks / notifications are marked as failed & monitor the amount of failures in a time period + alert on it.

### REST API Layer

- Notification Service can have a restapi layer (preference is FastAPI).
- Use cases include: Explicitly send a notification for a user, update a users notification preferences.
