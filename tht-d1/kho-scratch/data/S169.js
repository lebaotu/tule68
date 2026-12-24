makeLesson("S169", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "set",
        "Cạnh",
        0
      ],
      [
        "set",
        "Dài",
        50
      ],
      [
        "clear"
      ],
      [
        "dir",
        90
      ],
      [
        "go",
        -30,
        -20
      ],
      [
        "say",
        "Chọn cạnh"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "send",
            "Khung"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Khung"
      ],
      [
        "down"
      ],
      [
        "repeat",
        3,
        [
          [
            "move",
            [
              "var",
              "Dài"
            ]
          ],
          [
            "turn",
            120
          ],
          [
            "add",
            "Cạnh",
            1
          ]
        ]
      ],
      [
        "up"
      ],
      [
        "send",
        "Xong"
      ],
      [
        "say",
        "Ba cạnh"
      ]
    ],
    [
      1,
      [
        "receive",
        "Xong"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      2,
      [
        "flag"
      ],
      [
        "go",
        0,
        80
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Cạnh",
    "Dài"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        2,
        3,
        2,
        1
      ],
      "kind": "variable",
      "wrong": [
        "turn",
        90
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Cạnh": 3,
    "Dài": 50,
    "x": -30,
    "y": -20,
    "startX": -30,
    "dir": 90,
    "lines": 3,
    "say": "Ba cạnh"
  },
  "hint": "Quay thiếu:Đổi góc quay từ 120 thành 90.",
  "positions": [
    [
      -30,
      -20
    ],
    [
      120,
      40
    ],
    [
      0,
      80
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    70
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Bút vẽ. Chọn cạnh dài 50. Sau mỗi cạnh quay 120 độ, đúng một phần ba vòng, để khép khung ba cạnh.",
    "call": "Khung ba cạnh bằng nhau",
    "alt": 4
  },
  "pen": true
});
