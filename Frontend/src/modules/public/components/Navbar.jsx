import { Navbar, Nav, NavDropdown, Container } from 'react-bootstrap';

export default function NavigationBar() {
  return (
    <Navbar bg="white" expand="lg" className="shadow-sm">
      <Container>
        <Navbar.Brand href="#">
          <span className="fw-bold">ENDODONTIC<br />EXCELLENCE</span>
        </Navbar.Brand>
        <Navbar.Toggle aria-controls="basic-navbar-nav" />
        <Navbar.Collapse id="basic-navbar-nav">
          <Nav className="ms-auto">
            <NavDropdown title="About ▼" id="about-dropdown">
              <NavDropdown.Item href="#">Our Team</NavDropdown.Item>
              <NavDropdown.Item href="#">Location</NavDropdown.Item>
            </NavDropdown>
            
            <NavDropdown title="Services ▼" id="services-dropdown">
              <NavDropdown.Item href="#">Endodoncia</NavDropdown.Item>
              <NavDropdown.Item href="#">Ortodoncia</NavDropdown.Item>
            </NavDropdown>
            
            <Nav.Link href="#">Emergency Dentistry</Nav.Link>
            
            <NavDropdown title="Patient Experience ▼" id="patient-dropdown">
              <NavDropdown.Item href="#">Testimonials</NavDropdown.Item>
              <NavDropdown.Item href="#">FAQ</NavDropdown.Item>
            </NavDropdown>
            
            <Nav.Link href="#">Referring Doctors</Nav.Link>
            <Nav.Link href="#" className="text-primary">Call ▼</Nav.Link>
            <Nav.Link href="#" className="text-primary">Text ▼</Nav.Link>
          </Nav>
        </Navbar.Collapse>
      </Container>
    </Navbar>
  );
}