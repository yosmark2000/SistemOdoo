import { Container, Row, Col, Button, Navbar, Nav } from 'react-bootstrap'

export default function Hero() {
  return (
    <>
      <Navbar bg="light" expand="lg">
        <Container>
          <Navbar.Brand href="#">ENDODONTIC EXCELLENCE</Navbar.Brand>
          <Navbar.Toggle aria-controls="basic-navbar-nav" />
          <Navbar.Collapse id="basic-navbar-nav">
            <Nav className="ms-auto">
              <Nav.Link href="#">About</Nav.Link>
              <Nav.Link href="#">Services</Nav.Link>
              <Nav.Link href="#">Emergency</Nav.Link>
            </Nav>
          </Navbar.Collapse>
        </Container>
      </Navbar>

      <Container className="mt-5">
        <Row>
          <Col md={6}>
            <h1 className="display-4">See the Endodontic Excellence difference yourself!</h1>
            <Button variant="primary" size="lg" className="me-2">Call</Button>
            <Button variant="outline-secondary" size="lg">Text</Button>
          </Col>
          <Col md={6}>
            <div className="bg-light p-4 rounded">
              <h2 className="text-warning">★★★★★ 5.0</h2>
              <p>726 reviews</p>
            </div>
          </Col>
        </Row>
      </Container>
    </>
  )
}